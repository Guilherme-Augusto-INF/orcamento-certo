# Decisões técnicas

## D1 — HTML/CSS/JS puro, sem framework

**Decisão:** landing page e arquivos do kit em HTML/CSS/JS puro.
**Motivo:** custo zero, sem build, publicável direto no Cloudflare Pages,
manutenção simples. Framework não agrega para uma página estática.

## D2 — Formatos abertos no kit (HTML/CSV/Markdown)

**Decisão:** entregar planilha em `.html` + `.csv` e orçamento em `.html` +
`.md`, em vez de `.xlsx`.
**Motivo:** o cliente não precisa de Excel licenciado; abre no celular,
LibreOffice ou Google Planilhas. Evita dependência de geração de binário.
O `.html` imprimível cobre o caso "gerar PDF".

## D3 — Ponto único de configuração do checkout

**Decisão:** `CHECKOUT_URL` em `assets/app.js`, vazio por padrão.
**Motivo:** atualizar o link sem tocar no HTML; enquanto vazio, nenhuma
venda é simulada e um aviso é exibido. Mantém o site honesto e seguro.

## D4 — Validador + testes em Python (pytest)

**Decisão:** validador `scripts/validate_kit.py` e testes `tests/test_kit.py`.
**Motivo:** Python já disponível no ambiente; pytest é gratuito. Garante que
o kit não quebre e que arquivos existam e sejam válidos.

## D5 — Sem analytics/trackers

**Decisão:** não incluir scripts de terceiros.
**Motivo:** custo zero, privacidade e simplicidade. Pode ser adicionado
depois pelo titular, com aviso.

## D6 — Sem deploy e sem repositório remoto

**Decisão:** apenas código local.
**Motivo:** regra do pedido; publicação é ação do titular.