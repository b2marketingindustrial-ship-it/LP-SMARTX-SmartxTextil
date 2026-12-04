#!/usr/bin/env python3
"""Monta a saída que o plugin B2 LP Publisher (WordPress) lê da branch `wp-build`.

O plugin não roda build: ele espera o index.html na raiz e os arquivos que a
página usa, com caminhos absolutos a partir da raiz ("/assets/..."), como na
saída do Astro das outras LPs B2.

O que o script faz:
- copia o index.html trocando "assets/..." por "/assets/...";
- copia só os arquivos de assets/ que a página referencia (inclusive os das
  URLs absolutas de lp.smartx.com.br, como a imagem de compartilhamento);
- copia robots.txt e sitemap.xml;
- falha se algum arquivo referenciado não existir.

Uso: python3 scripts/build-wp.py [pasta_de_saida]   (padrão: dist)
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist").resolve()
EXTRAS = ["robots.txt", "sitemap.xml"]

# "assets/..." que não faz parte de outro caminho ou URL
RELATIVE = re.compile(r"(?<![\w/.:-])assets/")
# qualquer referência a um arquivo de assets/, relativa ou absoluta
REF = re.compile(r"assets/[\w./-]+\.(?:webp|png|jpe?g|svg|gif|avif|ico|mp4|webm|woff2?)")

html = (ROOT / "index.html").read_text(encoding="utf-8")
refs = sorted(set(REF.findall(html)))

missing = [r for r in refs if not (ROOT / r).is_file()]
if missing:
    sys.exit("Arquivos referenciados que não existem:\n  " + "\n  ".join(missing))

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

(OUT / "index.html").write_text(RELATIVE.sub("/assets/", html), encoding="utf-8")
for r in refs:
    dest = OUT / r
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / r, dest)
for name in EXTRAS:
    if (ROOT / name).is_file():
        shutil.copy2(ROOT / name, OUT / name)

unused = sorted(
    str(p.relative_to(ROOT)) for p in (ROOT / "assets").rglob("*") if p.is_file() and str(p.relative_to(ROOT)) not in refs
)
print(f"{OUT}: index.html + {len(refs)} arquivos de assets/ + {', '.join(EXTRAS)}")
if unused:
    print("Fora da saída (sem uso na página):\n  " + "\n  ".join(unused))
