# AGENTS.md — Instruções para agentes

Instruções específicas para qualquer agente que trabalhe neste projeto.
Complementam as instruções globais do OpenCode, não as substituem.

## Propósito

Manter e evoluir o **OrçamentoCerto**, um kit digital de venda para
prestadores autônomos. O projeto é estático (HTML/CSS/JS puro) e contém os
arquivos do produto em `produto/`.

## Regras do projeto

- **R$0 e sem serviços pagos.** Não introduzir dependências pagas, APIs
  pagas ou serviços que gerem custo.
- **Não criar contas** (Hotmart, Gumroad, Cloudflare, etc.) nem fazer deploy.
  O responsável legal é o titular; o agente só deixa a estrutura pronta.
- **Não inventar vendas, resultados ou depoimentos.** Não adicionar números
  comerciais fictícios além dos exemplos claramente marcados como
  ilustrativos.
- **Sem segredos no código.** O único ponto de configuração é
  `CHECKOUT_URL` em `assets/app.js`, que deve permanecer `""` por padrão.
- **Preservar acessibilidade e responsividade.** Manter `lang="pt-BR"`,
  `charset`, link "pular para conteúdo", foco visível e layout responsivo.
- **Não reescrever módulos inteiros** sem necessidade. Mudanças incrementais.
- **Não remover funcionalidades** existentes por conveniência.

## Fluxo ao alterar

1. Ler `README.md` e este arquivo.
2. Inspecionar o arquivo antes de editar.
3. Fazer mudança pequena e focada.
4. Rodar `python scripts/validate_kit.py` e `python -m pytest -q`.
5. Registrar decisões relevantes em `docs/decisoes/`.
6. Nunca alegar PASS sem executar.

## Arquivos-chave

- `index.html` + `assets/` — landing page.
- `produto/` — arquivos entregues ao cliente (não quebrar o formato).
- `scripts/validate_kit.py` — validador; mantê-lo em sincronia com
  `EXPECTED_FILES` se novos arquivos forem adicionados ao kit.
- `tests/test_kit.py` — testes; atualizar quando o kit mudar.

## O que NÃO fazer

- Não commitar, dar push, criar repositório remoto ou publicar.
- Não adicionar analytics/trackers de terceiros sem necessidade e aviso.
- Não embutir URLs de checkout reais no HTML/CSS (só em `app.js`).
- Não expor dados pessoais de clientes nos arquivos de exemplo.