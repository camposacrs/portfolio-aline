"""Gera o site com python build.py."""
from shutil import copytree

from portfolio.render import ROOT, render_page


def build(output=None):
    output = ROOT / "dist" if output is None else output
    pages = {
        "index.html": render_page("pt-BR", "en.html", "en", "Switch to English"),
        "en.html": render_page("en", "index.html", "pt-BR", "Mudar para português"),
    }
    copytree(ROOT / "assets", output / "assets", dirs_exist_ok=True)
    for name, html in pages.items():
        (output / name).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
    print("Site gerado em dist/index.html e dist/en.html")
