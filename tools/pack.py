"""Package a Mojulo cbbca99 web export for the static demo. Run from repo root."""
import gzip
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

LIMIT = 6_000_000
export = Path(sys.argv[1]).resolve()
assert export != Path.cwd().resolve()
banks = Path('assets/banks')
banks.mkdir(parents=True, exist_ok=True)
used = set()
packed = {}

def bank(raw):
    digest = hashlib.sha256(raw).hexdigest()[:16]
    data = gzip.compress(raw, compresslevel=6, mtime=0)
    paths = []
    for start in range(0, len(data), LIMIT):
        path = banks / f'{digest}-{start // LIMIT}.bin'
        path.write_bytes(data[start:start + LIMIT])
        used.add(path)
        paths.append('../' + path.as_posix())
    assert gzip.decompress(b''.join(Path(p[3:]).read_bytes() for p in paths)) == raw
    return paths

# Preserve the browser's original JSON parser and progress accounting.
reader = """const packed = PACKED;
  const read = async (u) => {
    if (packed[u]) {
      const chunks = await Promise.all(packed[u].map(async path => {
        const part = await fetch(path);
        if (!part.ok) throw new Error(path + ': ' + part.status);
        return part.arrayBuffer();
      }));
      const bytes = new Blob(chunks).stream().pipeThrough(new DecompressionStream('gzip'));
      const value = await new Response(bytes).json();
      got[u] = T[u]; tell(u);
      return value;
    }"""

def page(file):
    html = file.read_text()
    marker = 'const __mojGet = (() => {'
    offset = html.index('const T = ', html.index(marker)) + len('const T = ')
    sizes, end = json.JSONDecoder().raw_decode(html, offset)
    parts = {name: packed[name] for name in sizes if name in packed}
    imports = []
    # Hoist only literal JSON. All executable JS stays in the level.
    if file.stat().st_size > LIMIT:
        edits = []
        for match in re.finditer(r'(?:const \w+ = |for \(const bl of )(?=[\[{])', html):
            i = match.end()
            if html.find('\n', i) - i < 1_000_000:
                continue
            _, j = json.JSONDecoder().raw_decode(html, i)
            raw = html[i:j].encode()
            var = '__cityData' + str(len(imports))
            key = 'bank:' + var
            parts[key] = bank(raw)
            sizes[key] = len(raw)
            imports.append(f'const {var} = await __mojGet("{key}");')
            edits.append((i, j, var))
        for i, j, var in reversed(edits):
            html = html[:i] + var + html[j:]
    if parts:
        html = html[:offset] + json.dumps(sizes, separators=(',', ':')) + html[end:]
        token = 'const read = async (u) => {'
        assert html.count(token) == 1
        html = html.replace(token, reader.replace('PACKED', json.dumps(parts)), 1)
        insert = html.index('import * as THREE', offset)
        html = html[:insert] + '\n'.join(imports) + '\n' + html[insert:]
    Path('levels', file.name).write_text(html)

for file in (export / 'assets').rglob('*'):
    if file.is_file() and file.suffix != '.wav':
        dest = file.relative_to(export)
        if file.suffix == '.json' and file.stat().st_size > LIMIT:
            packed['../' + dest.as_posix()] = bank(file.read_bytes())
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, dest)
            used.add(dest)
for file in (export / 'levels').glob('*.html'):
    page(file)
if '--partial' not in sys.argv:
    shell = (export / 'game.html').read_text()
    assert len(list((export / 'levels').glob('*.html'))) == 9
    # The same three cues already ship as MP3 in the demo.
    for file in Path('assets').glob('*.mp3'):
        wav = file.with_suffix('.wav').as_posix()
        assert wav in shell
        shell = shell.replace(wav, file.as_posix())
    # Replace preload references to large banks with their actual chunks.
    for key, files in packed.items():
        shell = shell.replace(json.dumps(key[3:]), ','.join(json.dumps(f[3:]) for f in files))
    Path('game.html').write_text(shell)
    shutil.copytree(export / 'recipe', 'recipe', dirs_exist_ok=True)
    for folder in ('geometry', 'figures', 'banks'):
        for file in Path('assets', folder).iterdir():
            if file.is_file() and file not in used:
                file.unlink()
