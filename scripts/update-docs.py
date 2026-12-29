#!/usr/bin/env python3
"""Refresh the bundled three.js documentation copy from threejs.org.

Fetches the official docs index, downloads every unique page it links to,
converts each page to Markdown, and rebuilds references/threejs-docs.md
plus references/index.md. Files are only rewritten when the rebuilt
content differs from what is on disk, so an unchanged upstream leaves
the skill untouched. Prints a one-line JSON summary.

Usage: python3 scripts/update-docs.py [--check]
  --check  report whether upstream differs, write nothing,
           exit 0 when current, 10 when an update is available.
"""

import hashlib
import html
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

DOCS = "https://threejs.org/docs/"
PAGES = DOCS + "pages/"
SKILL_DIR = Path(__file__).resolve().parent.parent
REFERENCES = SKILL_DIR / "references"
MIRROR = Path.home() / "workspace" / "threejs-docs.md"
USER_AGENT = "claude-three-js-guide docs updater"


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8", "replace")


def parse_sidebar(index_html):
    """Return (entries, pages): sidebar order, unique pages with sections."""
    entries = 0
    pages = []
    seen = set()
    top = ""
    section = ""
    token = re.compile(
        r"<h2>([^<]+)</h2>|<h3>([^<]+)</h3>|<li><a href=\"([^\"]+)\"[^>]*>([^<]+)</a></li>"
    )
    for match in token.finditer(index_html):
        if match.group(1):
            top = html.unescape(match.group(1).strip())
            section = ""
        elif match.group(2):
            section = html.unescape(match.group(2).strip())
        elif match.group(3):
            entries += 1
            href = match.group(3).split("#")[0]
            name = html.unescape(match.group(4).strip())
            if href and href not in seen:
                seen.add(href)
                label = f"{top} / {section}" if section else top
                pages.append({"href": href, "name": name, "section": label})
    return entries, pages


class MarkdownConverter(HTMLParser):
    """Small HTML to Markdown converter for the docs page bodies."""

    BLOCKS = {"p", "div", "section", "article", "header", "footer", "main",
              "figure", "figcaption", "blockquote", "dl", "dt", "dd"}
    SKIP = {"script", "style", "nav"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip_depth = 0
        self.in_pre = False
        self.list_stack = []
        self.table = None
        self.cell = None
        self.link_stack = []
        self.code_depth = 0

    def emit(self, text):
        if self.cell is not None:
            self.cell.append(text)
        else:
            self.out.append(text)

    def blank(self):
        self.emit("\n\n")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in self.SKIP:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = min(int(tag[1]) + 1, 6)
            self.blank()
            self.emit("#" * level + " ")
        elif tag == "pre":
            self.in_pre = True
            self.blank()
            self.emit("```\n")
        elif tag == "code" and not self.in_pre:
            self.code_depth += 1
            self.emit("`")
        elif tag == "a":
            self.link_stack.append(attrs.get("href", ""))
            self.emit("[")
        elif tag in ("strong", "b"):
            self.emit("**")
        elif tag in ("em", "i"):
            self.emit("*")
        elif tag == "br":
            self.emit("\n")
        elif tag == "hr":
            self.blank()
            self.emit("---")
            self.blank()
        elif tag in ("ul", "ol"):
            self.list_stack.append(tag)
            self.blank()
        elif tag == "li":
            indent = "  " * max(len(self.list_stack) - 1, 0)
            marker = "1. " if self.list_stack and self.list_stack[-1] == "ol" else "- "
            self.emit("\n" + indent + marker)
        elif tag == "table":
            self.table = []
            self.blank()
        elif tag == "tr" and self.table is not None:
            self.table.append([])
        elif tag in ("td", "th") and self.table is not None:
            self.cell = []
        elif tag == "img":
            alt = attrs.get("alt", "")
            src = attrs.get("src", "")
            if src:
                self.emit(f"![{alt}]({src})")
        elif tag in self.BLOCKS:
            self.blank()

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip_depth = max(self.skip_depth - 1, 0)
            return
        if self.skip_depth:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.blank()
        elif tag == "pre":
            self.in_pre = False
            self.emit("\n```")
            self.blank()
        elif tag == "code" and not self.in_pre:
            self.code_depth = max(self.code_depth - 1, 0)
            self.emit("`")
        elif tag == "a":
            href = self.link_stack.pop() if self.link_stack else ""
            self.emit(f"]({href})" if href else "]")
        elif tag in ("strong", "b"):
            self.emit("**")
        elif tag in ("em", "i"):
            self.emit("*")
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            self.blank()
        elif tag in ("td", "th") and self.cell is not None:
            text = " ".join("".join(self.cell).split())
            self.table[-1].append(text.replace("|", "\\|"))
            self.cell = None
        elif tag == "table" and self.table is not None:
            rows = [row for row in self.table if row]
            if rows:
                width = max(len(row) for row in rows)
                rows = [row + [""] * (width - len(row)) for row in rows]
                lines = ["| " + " | ".join(rows[0]) + " |",
                         "| " + " | ".join(["---"] * width) + " |"]
                lines += ["| " + " | ".join(row) + " |" for row in rows[1:]]
                self.out.append("\n".join(lines))
            self.table = None
            self.blank()
        elif tag in self.BLOCKS:
            self.blank()

    def handle_data(self, data):
        if self.skip_depth:
            return
        if self.in_pre:
            self.emit(data)
        else:
            self.emit(re.sub(r"\s+", " ", data))

    def result(self):
        text = "".join(self.out)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"^[ \t]+(?=\|)", "", text, flags=re.M)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def page_body(page_html):
    match = re.search(r"<body[^>]*>(.*)</body>", page_html, re.S | re.I)
    return match.group(1) if match else page_html


def first_description(markdown):
    for block in markdown.split("\n\n"):
        text = block.strip()
        if not text or text.startswith(("#", "-", "|", "```")):
            continue
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = text.replace("`", "").replace("**", "")
        text = " ".join(text.split())
        if len(text) > 100:
            text = text[:100].rsplit(" ", 1)[0]
        return text
    return ""


def build():
    entries, pages = parse_sidebar(fetch(DOCS))
    if len(pages) < 100:
        raise SystemExit(f"sidebar parse looks wrong: only {len(pages)} pages")

    def load(page):
        converter = MarkdownConverter()
        converter.feed(page_body(fetch(PAGES + page["href"])))
        page["markdown"] = converter.result()
        page["description"] = first_description(page["markdown"])
        return page

    with ThreadPoolExecutor(max_workers=16) as pool:
        pages = list(pool.map(load, pages))

    parts = [
        "# three.js Documentation\n\n"
        f"Source: {DOCS} — all {len(pages)} pages ({entries} sidebar entries; "
        "TSL and global entries are anchors within their single pages, "
        "included in full below).\n"
    ]
    for page in pages:
        parts.append(
            f"---\n\n# {page['name']}\n\n"
            f"Section: {page['section']} · Source: {PAGES}{page['href']}\n\n"
            f"{page['markdown']}\n"
        )
    docs_md = "\n".join(parts)

    index_parts = [
        "# three.js documentation index\n\n"
        "Every page in `threejs-docs.md`, grouped the way the official "
        "sidebar groups it.\n"
        "Search the full text with `grep -n '^# ClassName$' "
        "references/threejs-docs.md`,\n"
        "then read from that line to the next `---` separator.\n"
    ]
    current = None
    group = []
    for page in pages + [None]:
        section = page["section"] if page else None
        if section != current:
            if group:
                index_parts.append(f"## {current} ({len(group)})\n")
                for item in group:
                    desc = item["description"]
                    line = f"- **{item['name']}**"
                    if desc:
                        line += f" — {desc}"
                    index_parts.append(line)
                index_parts.append("")
            current = section
            group = []
        if page:
            group.append(page)
    index_md = "\n".join(index_parts).rstrip() + "\n"
    return entries, pages, docs_md, index_md


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main():
    check_only = "--check" in sys.argv[1:]
    entries, pages, docs_md, index_md = build()
    targets = [(REFERENCES / "threejs-docs.md", docs_md),
               (REFERENCES / "index.md", index_md)]
    changed = []
    for path, content in targets:
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if digest(old) != digest(content):
            changed.append(path.name)
    summary = {
        "pages": len(pages),
        "sidebar_entries": entries,
        "docs_bytes": len(docs_md.encode("utf-8")),
        "index_bytes": len(index_md.encode("utf-8")),
        "changed": changed,
    }
    if check_only:
        print(json.dumps(summary))
        return 10 if changed else 0
    if changed:
        REFERENCES.mkdir(parents=True, exist_ok=True)
        for path, content in targets:
            path.write_text(content, encoding="utf-8")
        if MIRROR.parent.exists():
            MIRROR.write_text(docs_md, encoding="utf-8")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
