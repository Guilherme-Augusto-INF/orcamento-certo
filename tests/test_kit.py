"""Testes automatizados do kit OrçamentoCerto.

Executam o validador e checam invariantes dos arquivos do produto.
Rodar com:  python -m pytest -q
"""

from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "validate_kit.py"


def run_validator(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


def test_validator_all_pass():
    result = run_validator()
    assert result.returncode == 0, result.stdout + result.stderr
    assert "RESULTADO: PASS" in result.stdout


def test_expected_files_exist():
    for rel in [
        "index.html",
        "assets/styles.css",
        "assets/app.js",
        "produto/README-USO.md",
        "produto/planilha-controle-financeiro.html",
        "produto/planilha-controle-financeiro.csv",
        "produto/modelo-orcamento.html",
        "produto/modelo-orcamento.md",
    ]:
        path = ROOT / rel
        assert path.is_file(), f"faltando {rel}"
        assert path.stat().st_size > 0, f"vazio {rel}"


def test_csv_has_valid_rows():
    path = ROOT / "produto" / "planilha-controle-financeiro.csv"
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    assert rows, "CSV sem linhas"
    for row in rows:
        assert row["tipo"] in {"entrada", "saida"}
        float(row["valor"])  # não levanta erro


def test_checkout_url_is_placeholder_not_secret():
    js = (ROOT / "assets" / "app.js").read_text(encoding="utf-8")
    assert "CHECKOUT_URL" in js
    # O valor deve estar vazio (placeholder), nunca um segredo/URL real embutido.
    assert 'CHECKOUT_URL = ""' in js


def test_html_has_accessibility_basics():
    html = (ROOT / "index.html").read_text(encoding="utf-8").lower()
    assert 'lang="pt-br"' in html
    assert "charset" in html
    assert "skip-link" in html
    assert "<main" in html


def test_validator_fails_on_missing_root(tmp_path):
    result = run_validator("--root", str(tmp_path))
    assert result.returncode == 1
    assert "RESULTADO: FAIL" in result.stdout


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))