"""Writes whats-new.html from Papermail's CHANGELOG.md.

    python3 tools/whatsnew.py path/to/CHANGELOG.md
"""
import datetime, html, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
text = re.sub(r'<!--.*?-->', '', pathlib.Path(sys.argv[1]).read_text(), flags=re.S)


def inline(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(s.strip(), quote=False).replace("'", '’'))


def day(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {d:%B %Y}'


out = []
for part in re.split(r'(?m)^## ', text)[1:]:
    head, _, body = part.partition('\n')
    version, date = re.match(r'(\S+) \((\S+)\)', head).groups()
    items, intro = [], []
    for line in body.splitlines():
        if line.startswith('- '):
            items.append(line[2:])
        elif line.strip():
            intro.append(line)
    out.append(f'      <section class="release" id="v{version}">\n        <div class="when"><h2>{version}</h2><time datetime="{date}">{day(date)}</time></div>\n        <div class="what">')
    out += [f'          <p>{inline(p)}</p>' for p in intro]
    if items:
        out.append('          <ul>')
        out += [f'            <li>{inline(i)}</li>' for i in items]
        out.append('          </ul>')
    out.append('        </div>\n      </section>')

page = (root / 'tools' / 'whatsnew.template.html').read_text().replace('<!-- releases -->', '\n'.join(out).lstrip())
(root / 'whats-new.html').write_text(page)
print(sum(1 for o in out if 'class="release"' in o), 'versions')
