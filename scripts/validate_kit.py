#!/usr/bin/env python3
"""Validador do kit OrçamentoCerto.

Confere se todos os arquivos do produto existem, não estão vazios e
respeitam regras mínimas (CSV com cabeçalho válido, HTML com lang e
charset, Markdown não vazio). Não altera nada: apenas valida.

Uso:
    python scripts/validate_kit.py
    python scripts/validate_kit.py --root "C:/caminho/projeto"

Saída: imprime PASS/FAIL por arquivo e retorna código 1 se algo falhar.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

EXPECTED_FILES = [
    "produto/README-USO.md",
    "produto/planilha-controle-financeiro.html",
    "produto/planilha-controle-financeiro.csv",
    "produto/modelo-orcamento.html",
    "produto/modelo-orcamento.md",
    "index.html",
    "assets/styles.css",
    "assets/app.js",
]

CSV_HEADER = ["data", "tipo", "categoria", "descricao", "valor"]
VALID_TYPES = {"entrada", "saida"}


def check_exists(root: Path, rel: str) -> bool:
    path = root / rel
    if not path.is_file():
        print(f"FAIL  {rel}  (arquivo ausente)")
        return False
    if path.stat().st_size == 0:
        print(f"FAIL  {rel}  (arquivo vazio)")
        return False
    print(f"PASS  {rel}")
    return True


def check_html(root: Path, rel: str) -> bool:
    path = root / rel
    if not path.is_file():
        print(f"FAIL  {rel}  (arquivo ausente)")
        return False
    text = path.read_text(encoding="utf-8", errors="replace").lower()
    problems = []
    if "<html" not in text:
        problems.append("sem tag <html>")
    if 'lang="pt-br"' not in text:
        problems.append('sem lang="pt-br"')
    if "charset" not in text:
        problems.append("sem charset")
    if problems:
        print(f"FAIL  {rel}  ({'; '.join(problems)})")
        return False
    print(f"PASS  {rel}")
    return True


def check_csv(root: Path, rel: str) -> bool:
    path = root / rel
    if not path.is_file():
        print(f"FAIL  {rel}  (arquivo ausente)")
        return False
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh)
        try:
            header = next(reader)
        except StopIteration:
            print(f"FAIL  {rel}  (CSV vazio)")
            return False
        header = [h.strip().lower() for h in header]
        if header != CSV_HEADER:
            print(f"FAIL  {rel}  (cabeçalho {header} != {CSV_HEADER})")
            return False
        for i, row in enumerate(reader, start=2):
            if not row or all(not c.strip() for c in row):
                continue
            if len(row) != len(CSV_HEADER):
                print(f"FAIL  {rel}  (linha {i} com {len(row)} colunas)")
                return False
            tipo = row[1].strip().lower()
            if tipo not in VALID_TYPES:
                print(f"FAIL  {rel}  (linha {i} tipo inválido: {tipo!r})")
                return False
            try:
                float(row[4].replace(",", "."))
            except ValueError:
                print(f"FAIL  {rel}  (linha {i} valor não numérico: {row[4]!r})")
                return False
    print(f"PASS  {rel}")
    return True


def check_text(root: Path, rel: str) -> bool:
    path = root / rel
    if not path.is_file():
        print(f"FAIL  {rel}  (arquivo ausente)")
        return False
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        print(f"FAIL  {rel}  (vazio)")
        return False
    print(f"PASS  {rel}")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Valida os arquivos do kit OrçamentoCerto.")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Raiz do projeto (padrão: diretório pai de scripts/).",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    results: list[bool] = []
    for rel in EXPECTED_FILES:
        p = root / rel
        if rel.endswith(".html"):
            results.append(check_html(root, rel))
        elif rel.endswith(".csv"):
            results.append(check_csv(root, rel))
        else:
            # existência já coberta; texto não vazio
            results.append(check_text(root, rel) if p.is_file() else check_exists(root, rel))

    ok = all(results)
    print("-" * 40)
    print("RESULTADO:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())