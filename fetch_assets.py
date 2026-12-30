"""Fetch the official media for local play or testing. See RIGHTS.md."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import sleep
from urllib.request import urlopen

root = Path(__file__).resolve().parent
media = json.loads((root / 'media.json').read_text())
base = 'https://lastbenchwars.vercel.app/'

def fetch(name):
    path = root / 'public' / name
    if not path.resolve().is_relative_to((root / 'public').resolve()):
        raise ValueError(name)
    def matches(data):
        return hashlib.sha256(data).hexdigest() == media[name]
    if path.is_file():
        if matches(path.read_bytes()):
            return
        raise RuntimeError(f'{name} differs from manifest. Move it aside before retrying.')
    for attempt in range(3):
        try:
            with urlopen(base + name, timeout=60) as response:
                data = response.read(4 * 1024 * 1024)
            if not matches(data):
                raise ValueError(f'Integrity check failed for {name}')
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            return
        except (OSError, ValueError):
            if attempt == 2:
                raise
            sleep(2 ** attempt)

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=5) as workers:
        list(workers.map(fetch, media))
    print(f'Checked {len(media)} media files.')
