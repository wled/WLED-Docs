#!/usr/bin/env python3
"""One-off converter: Material for MkDocs sources -> Starlight.

Usage: python3 script/migrate_from_mkdocs.py [git-ref]

Reads docs/ from a git ref (default: main) and converts the pages in docs/ and
the static files in public/. Rerun it to pick up changes made to the MkDocs
version while the migration is in progress. Delete it once the migration is done.
"""
import html
import io
import pathlib
import posixpath
import re
import subprocess
import sys
import tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "docs"
PUBLIC = ROOT / "public"

# Pages written by hand for Starlight, never overwritten
HANDMADE = {"index.md"}
# Theme files that only made sense for Material
DROPPED = ("assets/overrides/", "assets/stylesheets/", "assets/js/")

# Material admonition type -> Starlight aside type
ASIDES = {
    "info": "note", "note": "note", "help": "note", "tldr": "note",
    "tip": "tip", "hint": "tip", "check": "tip", "success": "tip",
    "warning": "caution", "danger": "danger", "failure": "danger",
}
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)(?:\{([^}]*)\})?")
LINK = re.compile(r"(?<!!)\]\((?!https?:|mailto:|/|#)([^)\s]+)\)")
HTML_SRC = re.compile(r'(<(?:img|source|video)\b[^>]*?\bsrc=")(?!https?:|/|data:)([^"]+)')


def read_ref(ref):
    """Return {path below docs/: bytes} for a git ref."""
    data = subprocess.run(["git", "archive", ref, "docs"], cwd=ROOT, check=True, capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        return {m.name[len("docs/"):]: tar.extractfile(m).read() for m in tar if m.isfile()}


def take_indented(lines, start):
    """Collect the 4-space indented block at start; return (dedented lines, next index)."""
    lines = [re.sub(r"^\t", "    ", l) for l in lines]
    end = start
    while end < len(lines) and (not lines[end].strip() or lines[end].startswith("    ")):
        end += 1
    body = [line[4:] for line in lines[start:end]]
    while body and not body[-1].strip():
        body.pop()
    while body and not body[0].strip():
        body.pop(0)
    return body, end


def convert_blocks(lines):
    """Convert admonitions, details, tabs and annotations. Recurses into nested blocks."""
    out, i, fence = [], 0, None

    def gap():
        if out and out[-1].strip():
            out.append("")

    while i < len(lines):
        line = lines[i]
        mark = FENCE.match(line)
        if mark:
            if fence is None:
                fence = mark[1]
            elif mark[1].startswith(fence):
                fence = None
            out.append(line)
            i += 1
            continue
        if fence is not None:
            out.append(line)
            i += 1
            continue

        # Blocks nested in a list item keep the indentation of that item
        indent = line[: len(line) - len(line.lstrip())]
        text = line.strip()
        admonition = re.match(r'(!!!|\?\?\?\+?)\s*(\w+)(?:\s+"(.*)")?$', text)
        tab = re.match(r'=== "(.*)"$', text)

        if admonition or tab:
            rest = [l[len(indent):] if l.startswith(indent) else l.lstrip() if not l.strip() else "\0" + l for l in lines[i + 1:]]
            body, used = take_indented(rest, 0)
            body = convert_blocks(body)
            i += 1 + used
            gap()
            if tab:
                block = [f'<TabItem label="{tab[1]}">', "", *body, "", "</TabItem>"]
                if i < len(lines) and re.match(re.escape(indent) + '=== "', lines[i]):
                    more = True
                else:
                    more = False
                if not (out and out[-1] == "" and len(out) > 1 and out[-2] == indent + "</TabItem>"):
                    block.insert(0, "<Tabs>")
                if not more:
                    block.append("</Tabs>")
            elif admonition[1] == "!!!":
                kind = admonition[2].lower()
                title = (admonition[3] or "").strip("*")
                if not title and kind == "warning":
                    title = "Warning"  # Starlight would call it "Caution"
                block = [f":::{ASIDES[kind]}" + (f"[{title}]" if title else ""), *body, ":::"]
            else:
                opened = " open" if admonition[1].endswith("+") else ""
                block = [f"<details{opened}>", f"<summary>{admonition[3] or admonition[2].title()}</summary>", "", *body, "", "</details>"]
            out += [indent + l if l else "" for l in block]
            out.append("")
            while i < len(lines) and not lines[i].strip():
                i += 1
            continue

        if text == "{ .annotate }":
            # "Text. (1)" + annotate + "1.  Note" -> "Text. <Akemi>Note</Akemi>"
            j = i + 1
            while not lines[j].strip():
                j += 1
            note = re.match(r"\s*1\.\s+(.*)$", lines[j])[1]
            target = max(k for k in range(len(out)) if "(1)" in out[k])
            out[target] = out[target].replace("(1)", f"<Akemi>{note}</Akemi>")
            i = j + 1
            continue

        out.append(line)
        i += 1
    return out


def outside_code(lines, convert):
    """Apply convert() to everything except fenced code and code spans."""
    fence = None
    for line in lines:
        mark = FENCE.match(line)
        if mark:
            if fence is None:
                fence = mark[1]
            elif mark[1].startswith(fence):
                fence = None
        elif fence is None:
            spans = []

            def hide(match):
                spans.append(match[0])
                return f"\x01{len(spans) - 1}\x01"

            line = convert(CODE_SPAN.sub(hide, line))
            line = re.sub(r"\x01(\d+)\x01", lambda m: spans[int(m[1])], line)
        yield line


def convert_inline(path, files, warn):
    """Return a function converting images, attribute lists and relative links of one page."""
    folder = posixpath.dirname(path)

    def resolve(target):
        """MkDocs resolves relative targets against the source file."""
        name, _, anchor = target.partition("#")
        full = posixpath.normpath(posixpath.join(folder, name))
        if full not in files and full.replace("%20", " ") not in files:
            # Not a source file: the link is relative to the page URL instead
            full = posixpath.normpath(posixpath.join(path.removesuffix(".md"), name))
            if full + ".md" not in files:
                warn(f"{path}: unresolved relative target {target}")
                return target
        full = full.removesuffix(".md")
        return "/" + full + (f"#{anchor}" if anchor else "")

    def image(match):
        alt, src, attrs = match.groups()
        if not re.match(r"https?:|/", src):
            src = resolve(src)
        if not attrs:
            return f"![{alt}]({src})"
        lazy = "" if "loading=" in attrs else ' loading="lazy"'
        return f'<img src="{src}" alt="{html.escape(alt)}" {attrs.strip()}{lazy} />'

    def html_src(match):
        """Raw HTML is not rewritten by MkDocs: it is relative to the page URL."""
        full = posixpath.normpath(posixpath.join("/", path.removesuffix(".md"), match[2]))
        return match[1] + full

    def convert(line):
        line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)\{ \.md-button[^}]*\}", r'<LinkButton href="\2">\1</LinkButton>', line)
        line = IMAGE.sub(image, line)
        line = re.sub(r'(?<=\))\{ width="\d+" \}', "", line)  # has no effect on links
        line = re.sub(r"^\+ \|", r"\\+ |", line)  # table row, would start a list
        line = LINK.sub(lambda m: f"]({resolve(m[1])})", line)
        line = HTML_SRC.sub(html_src, line)
        return line.replace('<figure markdown="span">', "<figure>")

    return convert


def escape_mdx(line):
    """MDX parses braces and tags as JSX, so escape literal ones and close void tags."""
    line = re.sub(r"<(br|img|hr)\b([^>]*?)\s*/?>", r"<\1\2 />", line)
    line = re.sub(r"<(?!/?[A-Za-z])", r"\\<", line)
    return re.sub(r"(?<!\\)([{}])", r"\\\1", line)


def shift_headings(lines):
    """Starlight renders the title as h1, so move pages that use '# ' down one level."""
    if not any(re.match(r"# ", l) for l in outside_code(lines, lambda l: l) if not FENCE.match(l)):
        return lines
    fence, out, found = False, [], False
    for line in lines:
        if FENCE.match(line):
            fence = not fence
        elif not fence and re.match(r"#{1,5} ", line):
            found |= line.startswith("# ")
            line = "#" + line
        out.append(line)
    return out if found else lines


def convert_page(path, text, files, warn):
    """Convert one page; return (output path, text)."""
    _, matter, body = re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.M)
    title = re.search(r"^title:\s*(.*?)\s*$", matter, re.M)[1]
    front = ["---", f"title: {title}"]
    if re.search(r"^\s+- toc", matter, re.M):
        front.append("tableOfContents: false")
    front.append("---")

    # Lines that need no conversion stay byte-identical, so git blame keeps working
    lines = body.strip("\n").splitlines()
    lines = convert_blocks(shift_headings(lines))
    lines = list(outside_code(lines, convert_inline(path, files, warn)))

    joined = "\n".join(lines)
    starlight = [c for c in ("LinkButton", "TabItem", "Tabs") if f"<{c}" in joined]
    imports = []
    if starlight:
        imports.append(f'import {{ {", ".join(starlight)} }} from "@astrojs/starlight/components";')
    if "<Akemi>" in joined:
        imports.append('import Akemi from "@components/Akemi.astro";')
    if imports:
        path = path.removesuffix(".md") + ".mdx"
        lines = [*imports, "", *outside_code(lines, escape_mdx)]
    return path, "\n".join([*front, "", *lines]).rstrip() + "\n"


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else "main"
    files = read_ref(ref)
    warnings = []
    for name, data in files.items():
        if name in HANDMADE or name.startswith(DROPPED):
            continue
        if name.endswith(".md"):
            target, text = convert_page(name, data.decode(), files, warnings.append)
            target = CONTENT / target
            data = text.encode()
        else:
            target = PUBLIC / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"Converted {ref}: {len(files)} files", *warnings, sep="\n")


if __name__ == "__main__":
    main()
