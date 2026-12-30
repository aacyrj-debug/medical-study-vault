"""Offline static validator for the blank educational vault supplied with this package."""
import json
import re
from pathlib import Path
import sys

VAULT = Path(__file__).resolve().parent / "cofre-modelo"
FOLDERS = ["00 Inbox", "01 Prova de titulo", "02 Concurso", "03 Protocolos rapidos", "04 Projetos", "05 Templates"]
CONFIG = {"templates.json", "graph.json", "daily-notes.json", "core-plugins.json",
          "community-plugins.json", "appearance.json", "app.json"}

def unique_object(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate JSON key")
        out[k]=v
    return out

def validate(root):
    errors=[]
    if root.is_symlink() or not root.is_dir():
        return {"errors":["vault directory missing or link"]}
    if any(p.is_symlink() for p in root.rglob("*")):
        return {"errors":["symlinks not permitted"]}
    for d in FOLDERS+[".obsidian","01 Prova de titulo/temas","02 Concurso/temas"]:
        if not (root/d).is_dir(): errors.append("missing folder "+d)
    for d in ["04 Projetos","02 Concurso/temas"]:
        if not (root/d/".gitkeep").is_file(): errors.append("missing empty-directory marker "+d)
    themes=sorted((root/"01 Prova de titulo/temas").glob("*/Sobre este tema.md"))
    if len(themes)!=13: errors.append("expected 13 subject indexes")
    expected_numbers=[f"{i:02d}" for i in range(1,14)]
    if [p.parent.name[:2] for p in themes] != expected_numbers: errors.append("unexpected topic numbering")
    if len(list((root/"05 Templates").glob("*.md")))!=6: errors.append("expected six templates")
    cfg={}
    for name in sorted(CONFIG):
        try:
            cfg[name]=json.loads((root/".obsidian"/name).read_text(encoding="utf-8"),object_pairs_hook=unique_object)
        except (OSError,ValueError): errors.append("invalid or missing config "+name)
    try:
        if cfg["community-plugins.json"] != []: errors.append("community plugins must be absent")
        if (root/".obsidian/plugins").exists(): errors.append("plugin directory not permitted")
        if cfg["core-plugins.json"].get("sync") is not False or cfg["core-plugins.json"].get("publish") is not False: errors.append("sync/publish must be off in template")
        if cfg["templates.json"]["folder"]!="05 Templates": errors.append("template folder mismatch")
        daily=cfg["daily-notes.json"]
        if not (root/daily["folder"]).is_dir() or not (root/(daily["template"]+".md")).is_file():errors.append("daily template missing")
        groups=cfg["graph.json"]["colorGroups"]
        if [x["query"] for x in groups] != [f'path:"{p}"' for p in FOLDERS[:5]]:errors.append("graph folder queries mismatch")
    except (KeyError,TypeError,AttributeError): errors.append("incomplete config schema")
    notes={p.relative_to(root).with_suffix("").as_posix():p for p in root.rglob("*.md")}
    refs=0
    for note,p in sorted(notes.items()):
        try: text=p.read_text(encoding="utf-8")
        except (OSError,UnicodeError): errors.append("unreadable note "+note);continue
        text=re.sub(r"```.*?```","",text,flags=re.S)
        text=re.sub(r"`[^`]*`","",text)
        for m in re.finditer(r"\[\[([^\]]*)\]\]",text):
            target=m.group(1).split("|")[0].strip()
            refs+=1
            if not target: errors.append("blank link in "+note);continue
            match=[k for k in notes if k==target or k.endswith("/"+target)]
            if len(match)!=1: errors.append("unresolved/ambiguous link in "+note+": "+target)
    return {"notes":len(notes),"links":refs,"themes":len(themes),"configs":len(cfg),"errors":errors}

if __name__=="__main__":
    result=validate(VAULT)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(bool(result["errors"]))
