"""Build the support and privacy pages of the apps. No dependencies.

Each app has a folder in app-pages/ with its own sections; app-pages/shared/
holds what is the same for every app. Pages go to site/apps/<path>/.
"""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "app-pages"
LANGUAGES = {
    "en": {"name": "English", "privacy": "Privacy", "apps": "Apps", "support": "Support",
           "missing": "[contact email to be added]",
           "title": "App support and privacy", "intro": "Choose your app."},
    "de": {"name": "Deutsch", "privacy": "Datenschutz", "apps": "Apps", "support": "Support",
           "missing": "[Kontakt-E-Mail fehlt noch]",
           "title": "Support und Datenschutz der Apps", "intro": "Wähle deine App."},
}
MONTHS_DE = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
MONTHS_EN = "January February March April May June July August September October November December".split()


def read(path):
    return (SOURCE / path).read_text(encoding="utf-8")


def fill(text, values):
    # An unknown placeholder raises KeyError instead of reaching a page.
    return re.sub(r"\{\{(\w+)\}\}", lambda match: values[match[1]], text)


def contact(config, language):
    lines = [config["operator"], *config["address"].splitlines()]
    email = escape(config["email"])
    link = f'<a href="mailto:{email}">{email}</a>' if email else f'<mark>{LANGUAGES[language]["missing"]}</mark>'
    return "<br>".join([escape(line) for line in lines if line] + [link])


def day(value, language):
    parsed = date.fromisoformat(value)
    if language == "de":
        return f"{parsed.day}. {MONTHS_DE[parsed.month - 1]} {parsed.year}"
    return f"{MONTHS_EN[parsed.month - 1]} {parsed.day}, {parsed.year}"


def url(path, language, page=""):
    """English is the default; German pages are below de/."""
    parts = ["/apps", path, "de" if language == "de" else "", page]
    return "/".join(part for part in parts if part) + "/"


def layout(language, title, links, other, body):
    code = "de" if language == "en" else "en"
    nav = "".join(f'<a href="{href}">{label}</a>' for label, href in links)
    nav += f'<a href="{other}" hreflang="{code}" lang="{code}">{LANGUAGES[code]["name"]}</a>'
    return fill(read("shared/layout.html"),
                {"language": language, "title": title, "nav": nav, "body": body.strip()})


def app_page(config, app, page, language):
    words = LANGUAGES[language]
    values = {"app": escape(app["name"]), "devices": escape(app["devices"][language]),
              "contact": contact(config, language), "date": day(app["policyDate"], language),
              "lead": "", "sections": ""}
    sections = fill(read(f"{app['path']}/{page}.{language}.html"), values)
    if page == "privacy":
        # The first paragraph is the summary at the top of the page.
        values["lead"], sections = (part.strip() for part in sections.split("\n", 1))
    values["sections"] = sections.strip()
    body = fill(read(f"shared/{page}.{language}.html"), values)
    title = re.search(r"<h1>(.*?)</h1>", body)[1]
    if values["app"] not in title:
        title += f" – {values['app']}"
    links = [(words[name], url(app["path"], language, name)) for name in ("support", "privacy")]
    return layout(language, title, links, url(app["path"], "de" if language == "en" else "en", page), body)


def list_page(config, language):
    words = LANGUAGES[language]
    rows = "\n".join(
        f'<h2>{escape(app["name"])}</h2>\n<p>'
        + " · ".join(f'<a href="{url(app["path"], language, name)}">{words[name]}</a>' for name in ("support", "privacy"))
        + "</p>" for app in config["apps"])
    body = f'<h1>{words["title"]}</h1>\n<p class="lead">{words["intro"]}</p>\n{rows}'
    return layout(language, words["title"], [], url("", "de" if language == "en" else "en"), body)


def build(destination=ROOT / "site" / "apps"):
    config = json.loads(read("apps.json"))
    pages = {}
    for language in LANGUAGES:
        pages[url("", language)] = list_page(config, language)
        for app in config["apps"]:
            if not re.fullmatch(r"[a-z0-9-]+", app["path"]) or app["path"] == "de":
                raise ValueError(app["path"])
            for page in ("support", "privacy"):
                pages[url(app["path"], language, page)] = app_page(config, app, page, language)
            # The app's bare address leads to its support page.
            target = url(app["path"], language, "support")
            pages[url(app["path"], language)] = (
                f'<!DOCTYPE html>\n<html lang="{language}">\n<meta charset="utf-8">\n'
                f'<title>{escape(app["name"])} Support</title>\n'
                f'<meta http-equiv="refresh" content="0; url={target}">\n<a href="{target}">Support</a>\n</html>\n')
    for app in config["apps"]:
        for page in ("support", "privacy"):
            counts = {tuple(pages[url(app["path"], language, page)].count(tag) for tag in ("<h2>", "<tr>", "<details>"))
                      for language in LANGUAGES}
            if len(counts) != 1:
                raise ValueError(f"{app['path']}/{page}: English and German have different sections")
    for page in pages.values():
        for target in re.findall(r'href="(/[^"]*)"', page):
            if target not in pages:
                raise ValueError(f"Broken link: {target}")
    if destination.exists():
        shutil.rmtree(destination)
    for path, content in pages.items():
        folder = destination / path.removeprefix("/apps/")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(content, encoding="utf-8")
    return pages


if __name__ == "__main__":
    build()
