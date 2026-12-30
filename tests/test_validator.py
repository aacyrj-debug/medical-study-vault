import shutil,tempfile,unittest,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import validate_vault as v
class ValidatorTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/"vault"
        shutil.copytree(v.VAULT,self.root)
    def test_valid(self):
        r=v.validate(self.root);self.assertEqual(r["errors"],[])
        self.assertEqual((r["notes"],r["links"],r["themes"],r["configs"]),(28,90,13,7))
    def test_broken_link(self):
        (self.root/"Comece aqui.md").write_text("[[missing]]")
        self.assertTrue(v.validate(self.root)["errors"])
    def test_blank_link(self):
        (self.root/"Comece aqui.md").write_text("[[ ]]")
        self.assertTrue(v.validate(self.root)["errors"])
    def test_bad_json(self):
        (self.root/".obsidian/graph.json").write_text("{")
        self.assertTrue(v.validate(self.root)["errors"])
    def test_duplicate_json(self):
        (self.root/".obsidian/templates.json").write_text('{"folder":"05 Templates","folder":"05 Templates"}')
        self.assertTrue(v.validate(self.root)["errors"])
    def test_plugin(self):
        (self.root/".obsidian/community-plugins.json").write_text('["test-plugin"]')
        self.assertTrue(v.validate(self.root)["errors"])
    def test_sync_enabled(self):
        p=self.root/".obsidian/core-plugins.json";a=json.loads(p.read_text());a["sync"]=True;p.write_text(json.dumps(a))
        self.assertTrue(v.validate(self.root)["errors"])
    def test_missing_marker(self):
        (self.root/"04 Projetos/.gitkeep").unlink()
        self.assertTrue(v.validate(self.root)["errors"])
    def test_missing_theme(self):
        next((self.root/"01 Prova de titulo/temas").glob("*/Sobre este tema.md")).unlink()
        self.assertTrue(v.validate(self.root)["errors"])
    def test_symlink(self):
        (self.root/"link").symlink_to(self.root/"Comece aqui.md");self.assertTrue(v.validate(self.root)["errors"])
if __name__=="__main__":unittest.main()
