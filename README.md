# OrçamentoCerto

Kit digital de nicho para **prestadores de serviço autônomos** (barbeiros,
eletricistas, diaristas, manicures, pequenos reparos). Produto de "caixa
rápido": baixo custo de produção, venda por pagamento único, entrega
digital.

## O que é

Um kit com três peças que o cliente baixa e usa:

1. **Planilha de controle financeiro** (`.html` visual + `.csv` editável) —
   entradas, saídas, saldo, clientes/fiado e precificação.
2. **Modelo de orçamento** (`.html` imprimível + `.md`) — preencher, imprimir
   ou salvar em PDF e enviar ao cliente.
3. **Guia de uso** (`README-USO.md`) — passo a passo em português.

A entrega é feita pela plataforma de pagamento (Hotmart ou Gumroad) após a
compra. **Este repositório não processa vendas**: apenas contém a landing
page e os arquivos do kit.

## Estrutura

```
orcamento-certo/
├── index.html              # landing page (Cloudflare Pages)
├── assets/
│   ├── styles.css          # estilo único, responsivo e acessível
│   └── app.js              # JS puro; ponto único do link de pagamento
├── produto/                # arquivos entregues ao cliente
│   ├── README-USO.md
│   ├── planilha-controle-financeiro.html
│   ├── planilha-controle-financeiro.csv
│   ├── modelo-orcamento.html
│   └── modelo-orcamento.md
├── scripts/
│   └── validate_kit.py     # validador dos arquivos do kit
├── tests/
│   └── test_kit.py         # testes (pytest)
├── docs/
│   ├── requisitos/         # requisitos e critérios de aceite
│   ├── decisoes/           # decisões técnicas
│   ├── estrategia/         # estratégia de aquisição (SEO, conteúdo, comunidades)
│   └── relatorios/         # relatórios de validação
├── .gitignore
├── README.md
└── AGENTS.md
```

## Como vender (resumo)

1. Escolha a plataforma (Hotmart ou Gumroad) e **o titular legal** cria a
   conta — isso não é feito por este projeto.
2. Suba a pasta `produto/` como arquivo/entrega digital do produto.
3. Publique a landing page (`index.html` + `assets/`) no Cloudflare Pages.
4. Cole o link de checkout em `assets/app.js` na variável `CHECKOUT_URL`.
5. Divulgue conforme `docs/estrategia/estrategia-aquisicao.md`.

## Como atualizar o link de pagamento

Edite **apenas** uma linha em `assets/app.js`:

```js
var CHECKOUT_URL = "https://seu-link-hotmart-ou-gumroad";
```

- Enquanto estiver vazio (`""`), os botões apontam para a seção `#comprar` e
  um aviso é exibido. Nenhuma venda acontece no site.
- Ao preencher, os botões abrem o checkout em nova aba, com
  `rel="noopener noreferrer"`.

## Como rodar os testes

Requer Python 3 e `pytest`.

```bash
# instalar pytest (uma vez)
python -m pip install pytest

# validar os arquivos do kit
python scripts/validate_kit.py

# rodar os testes
python -m pytest -q
```

Resultado esperado: validador imprime `RESULTADO: PASS` e o pytest reporta
`6 passed`.

## Como atualizar o kit

- Edite os arquivos em `produto/`.
- Rode `python scripts/validate_kit.py` para garantir que nada quebrou.
- Suba a nova versão na plataforma de pagamento.

## Segurança e privacidade

- Sem segredos, tokens ou chaves no código.
- O `CHECKOUT_URL` é o único ponto de configuração e fica vazio por padrão.
- Nenhuma conta, deploy ou repositório remoto é criado por este projeto.

## Status

Código local, pronto para publicação manual. **Nenhuma venda foi realizada** e
nenhum resultado comercial é alegado. Ver `docs/relatorios/`.