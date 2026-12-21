"""Build the static Swift Platform directory. No API credentials or dependencies."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
# Repository suffix, category, purpose, documentation path, search terms, icon.
# A fragment targets the public repository README until a project site is live.
projects = [
    ("Math-Engine", "Engines", "Typeset LaTeX formulas with OpenType MATH and export editable math.",
     "#documentation", "formula rendering KaTeX MathML Typst fonts", "√"),
    ("Liquid", "Engines", "Render Liquid templates from Swift or the command line.",
     "", "Shopify CLI", "drop"),
    ("Typst", "Engines", "Compile Typst documents to PDF and preview changes in memory.",
     "documentation/swifttypst/", "publishing", "T"),
    ("JSON", "Libraries", "Parse exact decimals, validate schemas and apply JSON patches.",
     "", "streaming validation", "{ }"),
    ("CSV", "Libraries", "Read CSV rows and inspect parsing errors in Swift.",
     "documentation/csv/", "spreadsheet tables RFC 4180", "table"),
    ("MD", "Engines", "Compile Markdown with code highlighting, math and diagrams.",
     "documentation/swiftmd/", "GFM Mermaid KaTeX", "M↓"),
    ("GFM", "Libraries", "Parse GitHub Flavored Markdown into a typed syntax tree.",
     "documentation/swiftgfm/", "cmark AST", "#"),
    ("HTML", "Libraries", "Query and transform HTML documents with Swift.",
     "documentation/swifthtml/", "DOM SwiftSoup", "‹/›"),
    ("TOML", "Libraries", "Parse TOML configuration files into exact JSON values.",
     "documentation/toml/", "settings", "[ ]"),
    ("YAML", "Libraries", "Read YAML 1.2 documents using the core schema.",
     "documentation/yaml/", "configuration JSON", "Y"),
    ("MCP-SDK", "Integrations", "Build Model Context Protocol clients and servers.",
     "", "tools resources prompts", "nodes"),
    ("JSON-Hummingbird", "Integrations", "Validate JSON request bodies in Hummingbird applications.",
     "documentation/jsonhummingbird/", "HTTP server schema", "↔"),
]

def row(suffix, category, purpose, path, terms, icon):
    if not re.fullmatch(r"[a-zA-Z0-9-]+", suffix) or not re.fullmatch(r"#documentation|(?:documentation/[a-z0-9]+/)?", path):
        raise ValueError(suffix)
    repo = "Swift-" + suffix
    title = repo.replace("-", " ")
    source = "https://github.com/ThorFuchs/" + repo
    docs = source + path if path.startswith("#") else f"https://thorfuchs.github.io/{repo}/{path}"
    color = {"Math-Engine":"purple","Liquid":"teal","Typst":"blue","JSON":"orange","CSV":"green",
             "MD":"blue","HTML":"teal","TOML":"orange","MCP-SDK":"green"}.get(suffix,"purple")
    if icon in {"drop", "table", "nodes"}:
        icon = f'<svg viewBox="0 0 24 24"><use href="#{icon}"/></svg>'
    else:
        icon = escape(icon)
    return f'''<li data-group="{category}" data-terms="{escape(terms)}">
  <span aria-hidden="true" class="icon {color}">{icon}</span>
  <div><h2>{title}</h2><p>{escape(purpose)}</p></div>
  <a href="{docs}" aria-label="Documentation for {title}">Documentation</a>
  <a href="{source}" aria-label="Source for {title}">Source</a>
</li>'''

def build():
    if len(set(p[0] for p in projects)) != len(projects):
        raise ValueError("Duplicate project")
    rows = "\n".join(row(*p) for p in projects)
    waves = "\n".join(f'<path d="M0 {140+i*4} C122 {-1+i*9} 144 {235+i*8} 244 117 C318 {45+i*9} 350 {45+i*7} 440 {110+i*4}"/>' for i in range(-6,7))
    template = (ROOT / 'template.html').read_text(encoding="utf-8")
    page = template.replace("<!-- waves -->", waves).replace("<!-- projects -->", rows)
    if page.count('<li data-group=') != len(projects) or '<!-- waves -->' in page:
        raise ValueError("Check template markers")
    dest = ROOT / 'site'
    dest.mkdir(exist_ok=True)
    (dest / 'index.html').write_text(page, encoding="utf-8")

if __name__ == "__main__":
    build()
