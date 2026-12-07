"""Build site/ from the recipe .md files.

A recipe's grid comes from the ```yaml block under its "## Grid" heading.
Format:

    setup: [Preheat oven to 375°F]       # optional full-width rows on top
    notes: [tip, ...]                    # optional
    parts:                               # one small table per part
      - title: Sauce                     # title needed only with several parts
        id: sauce                        # needed only if another part uses it
        ingredients:
          - yogurt: 1/2 cup Greek yogurt # id: text, any order
        steps:                           # in cooking order
          - id: mix
            do: Whisk together
            with: [yogurt, ...]          # ingredients, earlier steps, or part ids
          - do: Final step               # last step: the rightmost cell

Ingredient rows are drawn in the order the steps use them.

Tags go in a "Tags: chicken, quick, warm" line after the closing ---,
and must come from TAGS.
Run: python build_site.py
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml
from PIL import Image, ImageFile

ROOT = Path(__file__).parent
SITE = ROOT / "site"
PHOTO_WIDTH = 800
MAX_STEP_COLUMNS = 5  # more than this runs off a printed letter page
TAGS = {
    "chicken", "beef", "pork", "seafood", "vegetarian",
    "instant-pot", "slow-cooker", "grill", "oven", "stovetop", "fried", "no-cook",
    "quick", "sweet", "savory", "spicy", "cold", "warm", "keto", "make-ahead",
}
CSS = """
body { font: 16px/1.45 Georgia, serif; max-width: 52rem; margin: 1rem auto; padding: 0 1rem; color: #222; }
a { color: #8a3b12; }
h1 { margin: .1rem 0 .3rem; }
.site-title { font-size: clamp(1.8rem, 5vw, 2.8rem); letter-spacing: -.02em; margin: .2rem 0 .1rem; color: #3a1a08; }
.site-sub { font-size: .95rem; color: #8a6a58; margin: 0 0 .6rem; font-style: italic; }
.nav, .footer { font-size: .85rem; color: #777; }
.footer { clear: both; margin-top: .5rem; }
.photo { float: right; max-width: 40%; max-height: 16rem; margin: 0 0 .5rem 1rem; border-radius: 6px; }
#search { width: 100%; font-size: 1.1rem; padding: .4rem; margin: .5rem 0; }
section ul { columns: 2; }
@media (max-width: 480px) { section ul { columns: 1; } }
table.grid { border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: .95rem; clear: both; }
@media (max-width: 480px) { table.grid { display: block; overflow-x: auto; font-size: .82rem; } }
.grid caption { text-align: left; font-weight: bold; font-size: 1.1rem; padding: .3rem 0; }
.grid td { border: 1px solid #555; padding: .3rem .5rem; vertical-align: middle; min-width: 5rem; }
.grid td.ing, .grid td.part { min-width: 11rem; }
.grid td.part { font-style: italic; background: #f3f3f3; }
.grid td.step { background: #fbf1e3; }
.grid td.setup { background: #e8eef5; font-style: italic; }
.tags a { display: inline-block; margin: 0 .3rem .3rem 0; padding: .05rem .5rem; border-radius: 1rem; background: #f3e6da; text-decoration: none; font-size: .85rem; }
details.prose { margin-top: 1.5rem; font-size: .9rem; color: #555; }
details.prose summary { cursor: pointer; color: #8a3b12; font-size: .9rem; }
details.prose summary:hover { text-decoration: underline; }
@media print { details.prose { display: block; } details.prose summary { display: none; } }
#cloud { text-align: center; line-height: 1.2; margin: .3rem 0 .5rem; }
#cloud button { font: inherit; color: #8a3b12; background: none; border: 1px solid transparent; border-radius: 1rem; padding: 0 .4rem; cursor: pointer; }
#cloud button.on { background: #8a3b12; color: #fff; }
#tabs { display: flex; flex-wrap: wrap; gap: .4rem; margin: .4rem 0 .3rem; }
.tab { font: inherit; cursor: pointer; border: 1px solid #c9a08a; border-radius: 1.5rem; padding: .25rem .8rem; background: none; color: #8a3b12; white-space: nowrap; }
.tab.on { background: #8a3b12; color: #fff; border-color: #8a3b12; }
.tab:hover:not(.on) { background: #f3e6da; }
.cnt { font-size: .78em; opacity: .75; }
@media print {
  body { margin: 0; max-width: none; font-size: 11pt; }
  .nav, .footer, #search, .tags { display: none; }
  h1 { font-size: 18pt; }
  h2 { font-size: 13pt; margin: .4rem 0; }
  .photo { max-height: 1.3in; }
  table.grid { break-inside: avoid; font-size: 10pt; margin: .4rem 0; }
  .grid td { padding: .15rem .35rem; }
  .prose { display: none; }
  @page { margin: .5in; }
}
"""


def check(grid):
    """Return a list of problems; empty means the grid can be drawn."""
    errors = []
    parts = grid.get("parts") or []
    if not parts:
        return ["no parts"]
    part_ids = [p["id"] for p in parts if p.get("id")]
    part_uses = {pid: 0 for pid in part_ids}
    for p in parts:
        name = p.get("title", "main")
        ingredients = [next(iter(i)) for i in p.get("ingredients") or []]
        steps = p.get("steps") or []
        if not steps:
            errors.append(f"{name}: no steps")
            continue
        for ref in ingredients + [s["id"] for s in steps if s.get("id")]:
            if ref in part_uses:
                errors.append(f"{name}: '{ref}' is also a part id; rename one of them")
        uses = {i: 0 for i in ingredients}
        column = {}
        for n, s in enumerate(steps):
            col = 1 + max((column.get(r, 0) for r in s.get("with") or []), default=0)
            column[s.get("id")] = col
            if not s.get("id") and n < len(steps) - 1:
                errors.append(f"{name}: step {n + 1} has no id, so no later step can use it")
            if s.get("id"):
                uses[s["id"]] = 0
            for ref in s.get("with") or []:
                if ref in uses and ref != s.get("id"):
                    uses[ref] += 1
                elif ref in part_uses and ref != p.get("id"):
                    part_uses[ref] += 1
                else:
                    errors.append(f"{name}: step {n + 1} uses unknown or later id '{ref}'")
        if col > MAX_STEP_COLUMNS:
            errors.append(f"{name}: {col} step columns, max {MAX_STEP_COLUMNS}; "
                          "split it into parts and merge them in a final part")
        last = steps[-1].get("id")
        for ref, count in uses.items():
            if ref == last:
                continue
            if count == 0:
                errors.append(f"{name}: '{ref}' is never used")
            elif count > 1:
                errors.append(f"{name}: '{ref}' is used {count} times")
        if last and uses.get(last):
            errors.append(f"{name}: final step '{last}' is used by another step")
    for pid, count in part_uses.items():
        if count != 1:
            errors.append(f"part '{pid}' is used {count} times, expected once")
    roots = [p for p in parts if not p.get("id")]
    if len(roots) != 1:
        errors.append(f"{len(roots)} parts have no id; exactly one main part must")
    return errors


def layout(part, part_titles):
    """Turn one part into table rows of (text, rowspan, colspan, kind) cells."""
    texts = {next(iter(i)): next(iter(i.values())) for i in part.get("ingredients") or []}
    steps = {s.get("id") or f"_{n}": s for n, s in enumerate(part["steps"])}
    final = list(steps)[-1]

    def build(ref):
        if ref in steps:
            kids = [build(r) for r in steps[ref].get("with") or []]
            return {"text": steps[ref]["do"], "kind": "step", "kids": kids,
                    "col": 1 + max((k["col"] for k in kids), default=0)}
        if ref in part_titles:
            return {"text": part_titles[ref], "kind": "part", "kids": [], "col": 0}
        return {"text": texts[ref], "kind": "ing", "kids": [], "col": 0}

    root = build(final)
    cells = []

    def place(node, row, end_col):
        start = row
        for k in node["kids"]:
            row = place(k, row, node["col"] - 1)
        rows = max(row - start, 1)
        cells.append((start, node["col"], node["text"], rows, end_col - node["col"] + 1, node["kind"]))
        return start + rows

    nrows = place(root, 0, root["col"])
    table = [[] for _ in range(nrows)]
    for row, col, text, rowspan, colspan, kind in sorted(cells):
        table[row].append((text, rowspan, colspan, kind))
    return table, root["col"] + 1


def grid_html(grid):
    parts = grid["parts"]
    order = {p.get("id"): n for n, p in enumerate(parts)}
    out = []
    for n, part in enumerate(parts):
        titles = {p["id"]: f"{p['title']} ({'see above' if order[p['id']] < n else 'see below'})"
                  for p in parts if p.get("id")}
        table, ncols = layout(part, titles)
        out.append('<table class="grid">')
        if part.get("title"):
            out.append(f'<caption>{html.escape(part["title"])}</caption>')
        if n == 0:
            for line in grid.get("setup") or []:
                out.append(f'<tr><td class="setup" colspan="{ncols}">{html.escape(line)}</td></tr>')
        for row in table:
            out.append("<tr>")
            for text, rowspan, colspan, kind in row:
                span = (f' rowspan="{rowspan}"' if rowspan > 1 else "") + \
                       (f' colspan="{colspan}"' if colspan > 1 else "")
                out.append(f'<td class="{kind}"{span}>{html.escape(text)}</td>')
            out.append("</tr>")
        out.append("</table>")
    if grid.get("notes"):
        out.append('<h2>Tips</h2><ul>' +
                   "".join(f"<li>{html.escape(t)}</li>" for t in grid["notes"]) + "</ul>")
    return "\n".join(out)


def split_md(text):
    """Return (title, header_md, {section: body_md}, footer_md)."""
    body, _, footer = text.partition("\n---\n")
    chunks = re.split(r"^## (.+)$", body, flags=re.M)
    title, _, header = chunks[0].strip().partition("\n")
    sections = dict(zip(chunks[1::2], (c.strip() for c in chunks[2::2])))
    return title.lstrip("# ").strip(), header, sections, footer.strip()


def page(title, body, css_path):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{css_path}"></head>
<body>{body}</body></html>
"""


def copy_photo(src, dest):
    if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        try:
            im.load()
        except OSError as e:
            print(f"WARNING {src.relative_to(ROOT)}: {e}; using what loads")
            ImageFile.LOAD_TRUNCATED_IMAGES = True
            im.load()
            ImageFile.LOAD_TRUNCATED_IMAGES = False
        im = im.convert("RGB")
        if im.width > PHOTO_WIDTH:
            im = im.resize((PHOTO_WIDTH, round(im.height * PHOTO_WIDTH / im.width)))
        im.save(dest, quality=80)


def build_recipe(md_path, failures):
    title, header, sections, footer = split_md(md_path.read_text(encoding="utf-8"))
    category = md_path.parent.name
    tags = []
    match = re.search(r"^Tags:(.*)$", footer, flags=re.M)
    if match:
        footer = (footer[:match.start()] + footer[match.end():]).strip()
        tags = [t.strip() for t in match.group(1).split(",") if t.strip()]
        unknown = [t for t in tags if t not in TAGS]
        if unknown:
            failures.append((md_path, [f"unknown tags {unknown}; add them to TAGS or fix the spelling"]))
    header = re.sub(r"^!\[.*\]\(.*\)\s*$", "", header, flags=re.M)
    body = [f'<p class="nav"><a href="../index.html">The Dragon Mist Cookbook</a> › {html.escape(category)}</p>']
    photo = md_path.with_suffix(".jpg")
    if photo.exists():
        copy_photo(photo, SITE / "img" / category / photo.name)
        body.append(f'<img class="photo" src="../img/{quote(category)}/{quote(photo.name)}" alt="">')
    body.append(f"<h1>{html.escape(title)}</h1>")
    if tags:
        body.append('<p class="tags">' + "".join(
            f'<a href="../index.html#tag={quote(t)}">{html.escape(t)}</a>' for t in tags) + "</p>")
    body.append(markdown.markdown(header))

    grid = None
    if "Grid" in sections:
        block = re.search(r"```yaml\n(.*?)```", sections.pop("Grid"), re.S)
        grid = yaml.safe_load(block.group(1)) if block else {}
        errors = check(grid)
        if errors:
            failures.append((md_path, errors))
            grid = None
    if grid:
        body.append(grid_html(grid))
        sections.pop("Ingredients", None)
    for name, text in sections.items():
        if grid and name == "Directions":
            body.append(f'<details class="prose"><summary>Original directions</summary>{markdown.markdown(text)}</details>')
        else:
            body.append(f"<h2>{html.escape(name)}</h2>{markdown.markdown(text)}")
    body.append(f'<p class="footer">{html.escape(footer)}</p>')

    out = SITE / category / (md_path.stem + ".html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(title, "\n".join(body), "../style.css"), encoding="utf-8")
    return category, title, f"{quote(category)}/{quote(out.name)}", bool(grid), tags


def main():
    SITE.mkdir(exist_ok=True)
    (SITE / "style.css").write_text(CSS, encoding="utf-8")
    failures, recipes = [], []
    for md_path in sorted(ROOT.glob("*/*.md")):
        if md_path.parent.name != "site":
            recipes.append(build_recipe(md_path, failures))

    categories = sorted({r[0] for r in recipes})
    counts = {}
    for r in recipes:
        for t in r[4]:
            counts[t] = counts.get(t, 0) + 1
    cat_counts = {cat: sum(1 for r in recipes if r[0] == cat) for cat in categories}

    # Category tab bar
    tabs = '<nav id="tabs"><button class="tab on" data-cat="">All</button>'
    for cat in categories:
        tabs += f'<button class="tab" data-cat="{html.escape(cat)}">{html.escape(cat)} <span class="cnt">{cat_counts[cat]}</span></button>'
    tabs += '</nav>'
    body = ['<h1 class="site-title">The Dragon Mist Cookbook</h1>',
            f'<p class="site-sub">{len(recipes)} family recipes. <a href="https://dragonmistforge.com">Tested in the forge.</a></p>',
            tabs,
            '<input id="search" type="search" placeholder="Search recipes or tags" autofocus>']

    # Tag cloud
    if counts:
        most = max(counts.values())
        body.append('<div id="cloud">' + " ".join(
            f'<button data-tag="{html.escape(t)}" '
            f'style="font-size:{0.85 + 1.4 * (n / most) ** 0.5:.2f}rem">'
            f'{html.escape(t)}</button>'
            for t, n in sorted(counts.items())) + "</div>")

    # Category sections
    for category in categories:
        items = "".join(f'<li data-tags="{" ".join(tags)}"><a href="{href}">{html.escape(t)}</a></li>'
                        for c, t, href, g, tags in recipes if c == category)
        body.append(f'<section data-cat="{html.escape(category)}"><h2>{html.escape(category)}</h2><ul>{items}</ul></section>')

    body.append("""<script>
const search = document.getElementById('search');
const picked = new Set();
let activeCat = '';

function filter() {
  const q = search.value.toLowerCase();
  for (const s of document.querySelectorAll('section')) {
    const catMatch = !activeCat || s.dataset.cat === activeCat;
    let any = false;
    for (const li of s.querySelectorAll('li')) {
      const tags = li.dataset.tags ? li.dataset.tags.split(' ') : [];
      const hit = catMatch
        && (li.textContent.toLowerCase().includes(q) || tags.some(t => t.startsWith(q)))
        && [...picked].every(t => tags.includes(t));
      li.hidden = !hit; any ||= hit;
    }
    s.hidden = !catMatch || !any;
  }
  for (const b of document.querySelectorAll('#cloud button'))
    b.classList.toggle('on', picked.has(b.dataset.tag));
  for (const b of document.querySelectorAll('.tab'))
    b.classList.toggle('on', b.dataset.cat === activeCat);
}

search.addEventListener('input', filter);

document.getElementById('cloud')?.addEventListener('click', e => {
  const t = e.target.closest('button')?.dataset.tag;
  if (!t) return;
  picked.has(t) ? picked.delete(t) : picked.add(t);
  filter();
});

document.getElementById('tabs').addEventListener('click', e => {
  const b = e.target.closest('.tab');
  if (!b) return;
  activeCat = b.dataset.cat;
  filter();
});

const m = location.hash.match(/^#tag=(.+)/);
if (m) { decodeURIComponent(m[1]).split(',').forEach(t => picked.add(t)); filter(); }
</script>""")
    (SITE / "index.html").write_text(page("The Dragon Mist Cookbook", "\n".join(body), "style.css"), encoding="utf-8")

    grids = sum(r[3] for r in recipes)
    print(f"{len(recipes)} recipes, {grids} with a grid, {len(failures)} failed the check")
    for path, errors in failures:
        print(f"FAIL {path.relative_to(ROOT)}")
        for e in errors:
            print(f"  {e}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
