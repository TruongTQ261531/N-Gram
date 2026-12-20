"""Download pinned BEIR source files used by the command-line example."""
from pathlib import Path
import hashlib
import json
import urllib.request

ROOT = Path(__file__).resolve().parent
PINS = {
    'scifact': 'b3b5335604bf5ee3c4447671af975ea25143d4f5',
    'nfcorpus': 'b5026a0e96e8a7ac4f95f482a596389289d46269',
    'fiqa': '979c07a7cb5ccc6ca009792241fa1250b98055dd',
}


def fetch(url):
    with urllib.request.urlopen(url, timeout=240) as response:
        return response.read()


def main():
    manifest = []
    for name, revision in PINS.items():
        repository = 'BeIR/' + name
        metadata_url = (
            'https://huggingface.co/api/datasets/' + repository
            + '/revision/' + revision + '?blobs=true'
        )
        metadata = json.loads(fetch(metadata_url))
        if metadata['sha'] != revision:
            raise ValueError('Dataset revision did not match the pin.')

        for file in metadata['siblings']:
            path = file['rfilename']
            if not path.endswith('.parquet'):
                continue
            local = ROOT / 'data' / name / 'source' / path
            local.parent.mkdir(parents=True, exist_ok=True)
            url = (
                'https://huggingface.co/datasets/' + repository + '/resolve/'
                + revision + '/' + path
            )
            data = local.read_bytes() if local.exists() else fetch(url)
            expected = file.get('lfs', {}).get('sha256')
            if expected:
                if hashlib.sha256(data).hexdigest() != expected:
                    raise ValueError('SHA-256 mismatch for ' + path)
            else:
                object_id = hashlib.sha1(
                    b'blob ' + str(len(data)).encode() + b'\0' + data
                ).hexdigest()
                if object_id != file['blobId']:
                    raise ValueError('Git object checksum mismatch for ' + path)
            local.write_bytes(data)
            manifest.append({
                'repository': repository,
                'revision': revision,
                'path': path,
                'sha256': hashlib.sha256(data).hexdigest(),
                'bytes': len(data),
                'license_reported_by_card': metadata.get('cardData', {}).get('license'),
            })
            print('verified', name, path, len(data), flush=True)

    (ROOT / 'download_manifest.json').write_text(
        json.dumps(manifest, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
