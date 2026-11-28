# Requisitos — OrçamentoCerto

## 1. Objetivo

Produto digital de nicho (caixa rápido) para prestadores de serviço
autônomos, vendido por pagamento único via Hotmart/Gumroad. O kit ajuda o
prestador a controlar o dinheiro e a enviar orçamentos profissionais.

## 2. Público-alvo

- Barbeiros, eletricistas, diaristas, manicures, pequenos prestadores de
  serviços locais.
- Pessoas que hoje anotam em papel/caderno e querem algo simples.
- Usuários de celular como dispositivo principal.

## 3. Requisitos funcionais

| ID | Requisito | Estado |
|----|-----------|--------|
| RF1 | Landing page estática (HTML/CSS/JS puro) | Atendido |
| RF2 | Hero, benefícios, "o que está incluído", como funciona, FAQ, CTA | Atendido |
| RF3 | Botão de compra com link em variável (`CHECKOUT_URL`) | Atendido |
| RF4 | Planilha de controle financeiro (`.html` + `.csv`) | Atendido |
| RF5 | Modelo de orçamento (`.html` imprimível + `.md`) | Atendido |
| RF6 | Guia de uso (`README-USO.md`) | Atendido |
| RF7 | Validador Python dos arquivos do kit | Atendido |
| RF8 | Testes automatizados (pytest) | Atendido |

## 4. Requisitos não funcionais

- **Responsivo:** layout funciona em desktop e celular.
- **Acessível:** `lang`, `charset`, skip-link, foco visível, estrutura
  semântica, `prefers-reduced-motion`.
- **Seguro:** sem segredos no código; link externo com `rel="noopener
  noreferrer"`.
- **Custo zero:** sem dependências pagas, sem serviços pagos.
- **Sem backend:** produto é arquivo; site é estático.

## 5. Critérios de aceite

- [x] `python scripts/validate_kit.py` imprime `RESULTADO: PASS`.
- [x] `python -m pytest -q` reporta `6 passed`.
- [x] `CHECKOUT_URL` vazio por padrão; nenhum link real embutido.
- [x] Landing page com todas as seções exigidas.
- [x] Arquivos do kit presentes e não vazios.
- [x] Nenhuma venda, deploy ou conta criada.

## 6. Fora de escopo

- Criar contas em plataformas.
- Processar pagamentos.
- Deploy automático.
- Suporte ao cliente.
- Versão paga/assinatura.