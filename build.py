"""Build the static Swift Platform directory. No API credentials or dependencies."""
from base64 import b64encode
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
# Repository name, category, purpose, documentation path, search terms, icon.
# A blank path opens a project site. DocC-only sites use their direct module URL.
projects = [
    ("Swift-Math-Engine", "Engines", "Typeset LaTeX formulas with OpenType MATH and export editable math.",
     "", "formula rendering KaTeX MathML Typst fonts Gallery SVG PDF OMML", "math"),
    ("Swift-Diagram-Engine", "Engines", "Draw diagrams and charts from source code or tabular data.",
     "", "Mermaid PlantUML Graphviz DOT Vega-Lite ECharts SVG gallery", "diagram"),
    ("Swift-Liquid", "Engines", "Render Liquid templates from Swift or the command line.",
     "", "Shopify CLI", "liquid"),
    ("Swift-Typst", "Engines", "Compile Typst documents to PDF and preview changes in memory.",
     "", "publishing PDF SVG HTML editor completion", "typst"),
    ("Swift-Markdown-Engine", "Engines", "Turn Markdown into web pages, PDF, e-books and Word files.",
     "", "Swift-MD SwiftUI-MD GFM HTML EPUB DOCX ODT Typst LaTeX math Mermaid editor streaming mdc", "markdown"),
    ("Swift-Content-Collections", "Libraries", "Validate content files and build snapshots for apps, websites and the command line.",
     "", "swift-content Markdown Liquid front matter static site Vapor CLI", "collections"),
    ("Swift-JSON", "Libraries", "Parse exact decimals, validate schemas and apply JSON patches.",
     "", "family streaming validation JSONPath", "json"),
    ("Swift-JSON-Macros", "Libraries", "Generate JSON coding for Swift models and check literals at compile time.",
     "", "family JSONCodable #json JSONPath compiler Codable", "json"),
    ("Swift-SQLite", "Libraries", "Store data safely in SQLite, with typed records and search.",
     "", "database storage transactions migrations full-text vector search embeddings changesets", "sqlite"),
    ("Swift-SQL", "Libraries", "Write SQL queries, changes and tables as Swift values.",
     "", "database query builder DSL SELECT statements bindings typed rows SQLite", "sql"),
    ("Swift-KV", "Libraries", "Map exact keys to values and never overwrite one by accident.",
     "", "key-value map dictionary exact bytes storage import", "kv"),
    ("Swift-Pivot", "Libraries", "Group, bin and compare rows to get the exact table a chart needs.",
     "", "pivot table cross table aggregate statistics data preparation", "pivot"),
    ("Swift-Highlight", "Libraries", "Color source code in 81 languages for websites and SwiftUI.",
     "", "syntax highlighting themes editor highlight.js attributed string", "highlight"),
    ("Swift-MCPFS", "Libraries", "Read the resources, tools and skills of MCP servers as files.",
     "", "Model Context Protocol filesystem FUSE mount agents", "mcpfs"),
    ("Swift-MCP-Extensions", "Libraries", "Add tool checks, durable tasks, HTTP hosting and traces to MCP servers.",
     "", "Model Context Protocol SDK schema validation Hummingbird OpenTelemetry SQLite", "mcp-extensions"),
    ("Swift-XLSX", "Libraries", "Read .xlsx workbooks with exact numbers, dates and formulas.",
     "", "Excel Numbers spreadsheet sheets cells", "xlsx"),
    ("Swift-CSV", "Libraries", "Read CSV rows and inspect parsing errors in Swift.",
     "documentation/csv/", "spreadsheet tables RFC 4180", "table"),
    ("Swift-GFM", "Libraries", "Parse GitHub Flavored Markdown into a typed syntax tree.",
     "documentation/swiftgfm/", "cmark AST", "#"),
    ("Swift-HTML", "Libraries", "Query and transform HTML documents with Swift.",
     "documentation/swifthtml/", "DOM SwiftSoup", "‹/›"),
    ("Swift-TOML", "Libraries", "Parse TOML configuration files into exact JSON values.",
     "documentation/toml/", "settings", "[ ]"),
    ("Swift-YAML", "Libraries", "Read YAML 1.2 documents using the core schema.",
     "documentation/yaml/", "configuration JSON", "Y"),
    ("CirclePost", "Libraries", "Send encrypted messages in small groups. Development preview.",
     "", "protocol MLS chat messaging end-to-end encryption Swift Kotlin Rust SDK server Cloudflare", "circlepost"),
    ("Swift-JSON-Hummingbird", "Integrations", "Validate JSON request bodies in Hummingbird applications.",
     "", "family HTTP server schema Hummingbird 2", "json"),
    ("Swift-JSON-Vapor", "Integrations", "Handle JSON requests and responses in Vapor 4 and Vapor 5.",
     "", "family HTTP server schema validation routes", "json"),
    ("Swift-Liquid-Hummingbird", "Integrations", "Render Liquid templates as HTML responses in Hummingbird applications.",
     "", "family HTTP server templates views Shopify Hummingbird 2 beta", "liquid"),
    ("Swift-Liquid-Vapor", "Integrations", "Render Liquid templates as views in Vapor 5 applications.",
     "", "family HTTP server templates views Shopify ViewRenderer Leaf beta", "liquid"),
    ("homebrew-tap", "Tools", "Check and change JSON and render Liquid templates from the terminal.",
     "", "command line jnc lqc swift-json liquid brew install macOS Linux", "cli"),
]
# Titles that differ from the repository name.
titles = {"Swift-Math-Engine": "Swift MathEngine", "homebrew-tap": "Swift CLI tools"}


def project_icon(icon):
    # Isolate each SVG's styles and keep the directory usable as a single file.
    if icon in {"circlepost", "collections", "math", "diagram", "liquid", "json", "cli", "typst", "pivot", "xlsx",
                "highlight", "mcpfs", "mcp-extensions", "sqlite", "sql", "kv", "markdown"}:
        data = (ROOT / "marks" / f"{icon}.svg").read_bytes()
        encoded = b64encode(data).decode("ascii")
        return f'<img class="icon {icon}" alt="" width="64" height="64" src="data:image/svg+xml;base64,{encoded}">'
    color = {"table": "green", "#": "purple",
             "‹/›": "teal", "[ ]": "orange", "Y": "purple"}[icon]
    label = ('<svg viewBox="0 0 24 24"><use href="#table"/></svg>'
             if icon == "table" else escape(icon))
    return f'<span aria-hidden="true" class="icon {color}">{label}</span>'


def row(repo, category, purpose, path, terms, icon):
    if not re.fullmatch(r"[a-zA-Z0-9-]+", repo) or not re.fullmatch(r"(?:documentation/[a-z0-9]+/)?", path):
        raise ValueError(repo)
    title = titles.get(repo, repo.replace("-", " "))
    source = "https://github.com/ThorFuchs/" + repo
    docs = f"https://thorfuchs.github.io/{repo}/{path}"
    keywords = f"{repo} {repo.replace('-', '')} {terms}"
    return f'''<li data-group="{category}" data-terms="{escape(keywords)}">
  {project_icon(icon)}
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
