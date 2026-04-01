# Copilot Instructions for AI Agents

## Visão Geral do Projeto
- Este é um site de livraria construído em Python, provavelmente usando Flask (veja `app/app.py`, `app/routes.py`).
- Estrutura principal:
  - `app/`: código da aplicação (rotas, modelos, formulários, utilitários, configurações)
  - `static/`: arquivos estáticos (CSS, JS, imagens)
  - `templates/`: templates HTML Jinja2
  - `tests/`: (vazio ou para testes)
  - `run.py`: ponto de entrada para rodar a aplicação

## Fluxo de Execução
- O arquivo `run.py` inicializa e executa a aplicação.
- Configurações adicionais estão em `app/config.py`.
- Rotas e lógica de negócio estão em `app/routes.py` e `app/app.py`.

## Convenções e Padrões
- Organização modular: cada responsabilidade em um arquivo (ex: `models.py` para modelos, `forms.py` para formulários).
- Templates HTML usam herança via `base.html`.
- CSS modularizado por função/página em `static/css/`.
- Scripts JS separados por funcionalidade em `static/js/`.
- Imagens organizadas em subpastas dentro de `static/img/`.

## Dependências e Ambiente
- Dependências listadas em `app/requeriments.txt` (atenção ao nome, não é o padrão `requirements.txt`).
- Para instalar: `pip install -r app/requeriments.txt`

## Testes
- Pasta `tests/` reservada para testes, mas pode estar vazia.
- Não há framework de testes explícito detectado; siga padrões do pytest/unittest se for adicionar.

## Dicas para Agentes
- Sempre confira o nome dos arquivos (ex: `requeriments.txt` com "q").
- Use caminhos relativos a partir da raiz do projeto.
- Para adicionar rotas, edite `app/routes.py` e registre no app principal.
- Para novos templates, adicione em `templates/` e referencie via renderização Jinja2.
- Para novos assets, siga a organização de `static/`.

## Exemplos de Padrão
- Nova rota: defina função em `routes.py` e use `@app.route`.
- Novo modelo: adicione classe em `models.py`.
- Novo formulário: crie classe em `forms.py`.

## Observações
- Não há README.md ou instruções de build/teste automatizadas.
- Siga padrões do Flask e mantenha a modularidade.

---

Seções incompletas ou dúvidas? Peça exemplos de uso real ou esclarecimentos sobre fluxos específicos.