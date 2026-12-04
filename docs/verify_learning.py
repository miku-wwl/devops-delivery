"""Verify the frozen reader files, their links, and the exact remote archive tag."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

from pypdf import PdfReader


LINK = re.compile(r'(?P<image>!?)\[[^\]\n]*\]\(\s*(?:<(?P<wrapped>[^>\n]*)>|(?P<plain>[^\s)]+))(?:\s+["\'][^\n]*?["\'])?\s*\)')
DEFINITION = re.compile(r'^\s*\[[^]\n]+\]:\s*(?:<([^>]+)>|(\S+))', re.M)
HTML_SOURCE = re.compile(r'(?P<attr>href|src)\s*=\s*["\']([^"\']+)["\']')


def paragraphs(text):
    for number, line in enumerate(text.splitlines(), 1):
        yield number, line


def local_target(source, dest):
    parsed = urlsplit(dest)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    if re.match(r'^\.\./\.\./(?:actions|releases|issues|pull)(?:/|$)',dest):
        return None
    path = unquote(parsed.path)
    return (source.parent / path).resolve()


def check_links(root, file_names):
    reference_count = 0
    errors = []
    for name in file_names:
        source = root / name
        document = source.read_text(encoding='utf-8-sig')
        marker = None
        for number,line in paragraphs(document):
            fence = re.match(r'^\s*(`{3,}|~{3,})',line)
            if fence:
                starter = fence[1][0]
                marker = None if starter==marker else starter if marker is None else marker
                continue
            if marker:
                continue
            targets = [m['wrapped'] or m['plain'] for m in LINK.finditer(line)]
            targets += [a or b for a,b in DEFINITION.findall(line)]
            targets += [url for _, url in HTML_SOURCE.findall(line)]
            for target in targets:
                resolved = local_target(source,target)
                if resolved is None:
                    continue
                reference_count += 1
                if not resolved.is_relative_to(root) or not resolved.exists():
                    errors.append(f'{name}:{number}: {target}')
    if errors:
        raise ValueError('Missing Markdown target(s):\n'+'\n'.join(errors))
    return reference_count


def file_hash(path):
    with path.open('rb') as f:
        from hashlib import file_digest
        return file_digest(f,'sha256').hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--manifest',type=Path)
    args=parser.parse_args()
    root=args.project.resolve()
    manifest=args.manifest or root/'docs/learning-assets.json'
    meta=json.loads(manifest.read_text(encoding='utf-8'))
    docs=meta['markdown']
    count=check_links(root,docs)
    print(f'Markdown: {len(docs)} files, {count} local targets verified')
    expected={}
    for item in meta['pdfs']:
        path=root/item['path']
        if file_hash(path)!=item['sha256'] or len(PdfReader(path).pages)!=item['pages']:
            raise ValueError('Frozen PDF changed: '+item['path'])
        expected[path.name]=item['sha256']
    print(f'PDF: {len(expected)} files, {sum(p["pages"] for p in meta["pdfs"])} pages, hashes verified')
    if meta.get('pdfZip'):
        item=meta['pdfZip']
        path=root/item['path']
        if file_hash(path)!=item['sha256']:
            raise ValueError('Frozen PDF ZIP changed: '+item['path'])
        with ZipFile(path) as archive:
            members=[n for n in archive.namelist() if not n.endswith('/')]
            if archive.testzip() or len(members)!=len(expected):
                raise ValueError('Invalid publication ZIP')
            if {Path(n).name:sha256(archive.read(n)).hexdigest() for n in members}!=expected:
                raise ValueError('Publication ZIP entries differ from the frozen PDFs')
        print('PDF ZIP: all entries match the frozen PDFs')
    tag=meta['archive']['tag']
    ref='refs/tags/'+tag+'^{}'
    output=subprocess.check_output(['git','ls-remote','--tags','origin',ref],cwd=root,text=True,timeout=35).strip()
    expected_ref=meta['archive']['source']+'\t'+ref
    if output!=expected_ref:
        raise ValueError('Remote historical tag does not resolve to the frozen source')
    print(f'Archive: {tag} resolves to {meta["archive"]["source"]}')


if __name__=='__main__':
    main()
