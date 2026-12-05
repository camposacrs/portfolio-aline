"""Renderização das páginas a partir de conteúdo e templates compartilhados."""
import json
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
LATTES_URL = "https://lattes.cnpq.br/1026084833654918"
SECTIONS = ("publicacoes", "cv", "contato")


def load_content(name):
    return json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))


def render_template(name, context):
    source = (ROOT / "templates" / f"{name}.html").read_text(encoding="utf-8")
    return Template(source).substitute(context)


def render_publications(language, labels):
    rows = []
    for item in load_content("publications"):
        links = [
            f'<a class="pub-action" href="{escape(link["url"])}">{escape(link["label"])}</a>'
            for link in item["links"]
        ]
        rows.append(render_template("publication", {
            "id": escape(item["id"]), "title": escape(item["title"][language]),
            "citation": escape(item["citation"][language]), "links": " ".join(links),
            "details": labels["details"],
        }))
    return render_template("publicacoes", {"items": "\n".join(rows)})


def render_page(language, other_page, other_lang, switch_label):
    labels = {key: escape(value) for key, value in load_content(language).items()}
    labels["lattes_url"] = LATTES_URL
    navigation = [f'<a href="#inicio" aria-current="location">{labels["home"]}</a>']
    sections = []
    for key in SECTIONS:
        title = labels[key]
        navigation.append(f'<a href="#{key}">{title}</a>')
        extra = ""
        if key == "publicacoes":
            extra = f'<a class="more-publications" href="{LATTES_URL}">{labels["more"]}</a>'
            content = render_publications(language, labels)
        else:
            content = render_template(key, labels)
        sections.append(render_template("section", {
            "id": key, "title": title, "extra": extra, "content": content,
        }))
    return render_template("index", {
        **labels, "menu": "\n".join(navigation), "sections": "\n".join(sections),
        "other_page": other_page, "other_lang": other_lang,
        "switch_label": switch_label, "switch_code": other_lang[:2].upper(),
    })
