# Relatório de validação — OrçamentoCerto

Data: 2026-11-28
Ambiente: Windows, Python 3.14.7, pytest 9.2.0, Node 24.22.3

## Comandos executados

### Validador do kit
```
python scripts/validate_kit.py
```
Saída:
```
PASS  produto/README-USO.md
PASS  produto/planilha-controle-financeiro.html
PASS  produto/planilha-controle-financeiro.csv
PASS  produto/modelo-orcamento.html
PASS  produto/modelo-orcamento.md
PASS  index.html
PASS  assets/styles.css
PASS  assets/app.js
----------------------------------------
RESULTADO: PASS
```

### Testes
```
python -m pytest -q
```
Saída:
```
......                                                                   [100%]
6 passed in 0.47s
```

## Resultado

| Verificação | Resultado |
|-------------|-----------|
| Validador do kit | PASS |
| Testes (pytest) | PASS (6/6) |
| Arquivos do kit presentes e não vazios | PASS |
| `CHECKOUT_URL` vazio por padrão | PASS |
| Acessibilidade básica (lang, skip-link, main) | PASS |
| Validador reprova em raiz vazia | PASS |

## Limitações

- Nenhuma venda, deploy ou conta foi criada (por regra).
- Testes cobrem estrutura e invariantes; não há teste de navegador/visual.
- A aparência final deve ser conferida manualmente no celular e desktop.

## Pendências (não bloqueantes)

- Definir `CHECKOUT_URL` quando o titular publicar o produto.
- Validar layout em dispositivos reais.