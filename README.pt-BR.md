# Cofre-modelo de estudos médicos
Modelo educacional reutilizável para organizar estudo de prova de título ou concurso. Contém 13 índices temáticos em branco, seis templates, caderno de erros, formatos de questão/flashcard, cronograma reverso e grafo. **Não é curso, prontuário, edital oficial, diretriz clínica nem sistema de apoio à decisão.** Não inclui questões, casos de pacientes, conteúdo de cursos ou trechos de diretrizes.

## Como usar
Instale manualmente o [Obsidian oficial](https://obsidian.md/download), se desejar. Extraia este pacote em nova pasta local e abra cofre-modelo como um vault independente. Abra "Comece aqui" e Ctrl+G para o grafo. Adapte os temas ao edital oficial publicado, sem prever data. [SBMFC](https://sbmfc.org.br/concurso-atual/).

Não coloque dados reais de pacientes nem informações pessoais ou credenciais. Use só conteúdo próprio ou explicitamente licenciado e casos exclusivamente fictícios. Configurações iniciais desativam sincronização e publicação; isso não bloqueia o usuário de ativá-las e não garante confidencialidade. Não mescle com cofres clínicos ou pessoais existentes.

## Verificação
Python 3.10+; sem dependências extras:
```sh
python validate_vault.py
python -m unittest discover -s tests -v
```
Validação estática de estrutura, links e configurações, sem instalação de software, rede ou acesso a outros cofres. A execução visual em Obsidian não foi homologada. Retiramos o instalador PowerShell original e seu prompt para não contornar políticas nem afirmar sucesso de instalação sem teste.

O titular autorizou MIT para o código próprio de validação e testes e CC BY 4.0 para os modelos educacionais originais em Markdown. Escopo e atribuição: LICENSE-SCOPE.md e LICENSE-TEMPLATES.md. Não são licenciados Obsidian, materiais oficiais de prova ou outros conteúdos de terceiros. Sem afiliação oficial ao Obsidian ou à SBMFC.
