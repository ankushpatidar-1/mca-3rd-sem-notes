#!/usr/bin/env python3
"""Copy the five subjects into Docusaurus. Never modify the source vault."""
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from io import BytesIO
import argparse
import hashlib
import json
import posixpath
import re
import zipfile

PROJECT = Path(__file__).resolve().parents[1]
SUBJECTS = [
    ('python', 'python', 'Python', 'PY', 'Learn Python with short steps and worked programs.'),
    ('AI', 'artificial-intelligence', 'Artificial Intelligence', 'AI', 'Study search, logic, planning, and intelligent systems.'),
    ('machine_learning', 'machine-learning', 'Machine Learning', 'ML', 'Learn models, neural networks, and worked sums.'),
    ('data_mining', 'data-mining', 'Data Mining', 'DM', 'Prepare mining methods, Apriori, and data analysis.'),
    ('advanced_DBMS', 'advanced-dbms', 'Advanced DBMS', 'DB', 'Study object databases, transactions, maps, and web data.'),
]
NAMED = {
    '00 Start Here.md': ('start-here', 'Start here', 0),
    '01 Important Topics and Repeated Questions.md': ('important-topics', 'Important topics and counts', 1),
    '02 Syllabus and Unit Map.md': ('syllabus', 'Syllabus and unit map', 20),
    '03 Final Revision Checklist.md': ('revision', 'Revision checklist', 21),
    '04 Easy Word Meanings.md': ('word-meanings', 'Easy word meanings', 22),
    '05 Extra Old Paper Questions.md': ('extra-questions', 'Extra old-paper questions', 23),
    'Question Register.md': ('question-register', 'All old-paper questions', 24),
    'Programs/README.md': ('programs', 'Practice programs', 26),
    'Sources/README.md': ('source-info', 'About the source papers', 27),
}

def clean_admin(text):
    # Remove only the old delivery/copy instructions; retain exam content.
    lines, result, skip = text.splitlines(), [], False
    for line in lines:
        if re.match(r'^## ', line):
            skip = line.startswith('## Put ') and 'Obsidian' in line
        if not skip:
            result.append(line)
    return '\n'.join(result).strip() + '\n'

def slugify(value):
    value = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', value)
    value = value.replace('`', '').replace('*', '').lower()
    return re.sub(r'[^a-z0-9]+', '-', value).strip('-') or 'section'

def doc_info(relative):
    key = relative.as_posix()
    if key in NAMED:
        return NAMED[key]
    unit = re.match(r'Unit ([1-5])\b', relative.name)
    if unit:
        number = int(unit.group(1))
        label = re.sub(r'^Unit \d+\s*', '', relative.stem)
        return f'unit-{number}', f'Unit {number}: {label}', 9 + number
    return slugify(relative.stem), relative.stem, 50

def add_heading_ids(text):
    result, headings, seen, fence = [], [], {}, False
    for line in text.splitlines():
        if line.startswith('```'):
            fence = not fence
        match = re.match(r'^(#{2,6}) (.+?)\s*$', line) if not fence else None
        if match:
            level, title = len(match.group(1)), match.group(2)
            explicit = re.search(r'\s+\{#([^}]+)\}$', title)
            if explicit:
                anchor = explicit.group(1)
                title = title[:explicit.start()]
            else:
                base = slugify(title)
                n = seen.get(base, 0)
                seen[base] = n + 1
                anchor = base if n == 0 else f'{base}-{n}'
                line += f' {{#{anchor}}}'
            headings.append({'level': level, 'title': title, 'anchor': anchor})
        result.append(line)
    return '\n'.join(result) + '\n', headings

def safe_files(directory):
    files = []
    for file in directory.rglob('*'):
        parts = file.relative_to(directory).parts
        if any(p.startswith('.') or p == '__pycache__' for p in parts):
            continue
        if file.is_symlink():
            raise ValueError(f'Symlinks are not imported: {file}')
        if file.is_file() and file.suffix in {'.md', '.pdf', '.py', '.lisp', '.csv', '.json', '.txt'}:
            files.append(file)
    return sorted(files)

def resolve_source(file, target, subject_root):
    target = unquote(target).rstrip('\\')
    raw = Path(target)
    choices = [file.parent / raw, subject_root / raw]
    if not raw.suffix:
        choices = [p.with_suffix('.md') for p in choices] + choices
    for candidate in choices:
        candidate = candidate.resolve()
        if candidate.is_relative_to(subject_root) and candidate.is_file():
            return candidate
    matches = [p for p in subject_root.rglob(raw.name + ('.md' if not raw.suffix else '')) if p.is_file()]
    if len(matches) == 1:
        return matches[0].resolve()
    raise ValueError(f'Cannot resolve {target!r} from {file.relative_to(subject_root)}')

def md_label(value):
    return value.replace('\\', '').replace('|', '\\|').replace('[', '\\[').replace(']', '\\]')

def plain_text(text):
    text = re.sub(r'\{#[^}]+\}', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = re.sub(r'```[^\n]*', ' ', text)
    return re.sub(r'\s+', ' ', re.sub(r'[#*`|>]', ' ', text)).strip()

def import_vault(vault):
    manifest = {'version': 1, 'subjects': [], 'assets': [], 'wikiLinksConverted': 0}
    summaries, search = [], []
    complete_archive = BytesIO()
    complete = zipfile.ZipFile(complete_archive, 'w', zipfile.ZIP_DEFLATED)
    for folder, slug, title, short, description in SUBJECTS:
        source = (vault / folder).resolve()
        if not source.is_dir():
            raise ValueError(f'Missing subject folder: {folder}')
        files = safe_files(source)
        md_files = [p for p in files if p.suffix == '.md']
        mapping, headings_by_file, texts = {}, {}, {}
        for file in md_files:
            name, label, order = doc_info(file.relative_to(source))
            if name in [v['name'] for v in mapping.values()]:
                raise ValueError(f'Duplicate document name: {name}')
            mapping[file.resolve()] = {'name': name, 'label': label, 'order': order}
            prepared, headings = add_heading_ids(clean_admin(file.read_text()))
            texts[file.resolve()], headings_by_file[file.resolve()] = prepared, headings
        docs = PROJECT / 'docs' / slug
        docs.mkdir(parents=True, exist_ok=True)
        assets = PROJECT / 'static' / 'downloads' / slug
        assets.mkdir(parents=True, exist_ok=True)
        subject_archive = BytesIO()
        with zipfile.ZipFile(subject_archive, 'w', zipfile.ZIP_DEFLATED) as z:
            for file in files:
                rel = file.relative_to(source)
                data = clean_admin(file.read_text()).encode() if file.suffix == '.md' else file.read_bytes()
                z.writestr(str(Path(folder) / rel), data)
                complete.writestr(str(Path(folder) / rel), data)
                if file.suffix != '.md':
                    dest = assets / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(data)
                    manifest['assets'].append({'path': str(dest.relative_to(PROJECT / 'static')), 'sha256': hashlib.sha256(data).hexdigest()})
        (assets / 'complete-notes.zip').write_bytes(subject_archive.getvalue())
        documents = []
        def convert_target(file, target, caption=None):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith('#'):
                return target
            found = resolve_source(file, parsed.path, source)
            fragment = parsed.fragment
            if found.suffix == '.md':
                destination = docs / (mapping[found]['name'] + '.md')
                # Aliases in the DBMS count table include the answer number.
                part = re.search(r'(?:Answer\s+)?(\d\.\d+)\s*$', caption or '')
                if not fragment and part:
                    for heading in headings_by_file[found]:
                        if re.match(r'Answer\s+' + re.escape(part.group(1)) + r'\b', heading['title']):
                            fragment = heading['anchor']
                            break
                if fragment:
                    candidates = headings_by_file[found]
                    match = next((h for h in candidates if h['title'] == fragment or h['anchor'] == fragment), None)
                    if match:
                        fragment = match['anchor']
                path = './' + destination.name
            else:
                path = '/downloads/' + slug + '/' + quote(found.relative_to(source).as_posix(), safe='/')
            return path + ('?' + parsed.query if parsed.query else '') + ('#' + quote(fragment, safe='-') if fragment else '')
        for file, info in mapping.items():
            text = texts[file]
            output, fence = [], False
            for line in text.splitlines():
                if line.startswith('```'):
                    fence = not fence
                if not fence:
                    def normal(m):
                        target = m.group(2).strip('<>')
                        if target.startswith(('http:', 'https:', 'mailto:', '#')):
                            return m.group(0)
                        return '[' + m.group(1) + '](' + convert_target(file, target) + ')'
                    line = re.sub(r'\[([^\]\n]+)\]\(([^)\n]+)\)', normal, line)
                    def wiki(m):
                        manifest['wikiLinksConverted'] += 1
                        value = m.group(1)
                        target, separator, alias = value.partition('|')
                        target = target.rstrip('\\')
                        caption = alias if separator else target.split('/')[-1].split('#')[-1]
                        return '[' + md_label(caption) + '](' + convert_target(file, target, caption) + ')'
                    line = re.sub(r'\[\[([^\]]+)\]\]', wiki, line)
                output.append(line)
            text = '\n'.join(output).strip() + '\n'
            first = re.search(r'^# (.+)$', text, re.M)
            page_title = first.group(1) if first else info['label']
            if first:
                text = text[:first.start()] + text[first.end():]
                text = text.lstrip('\n')
            if info['name'] == 'start-here':
                text = '[Open papers and download the full notes](./downloads.md).\n\n' + text
            if info['name'] == 'programs':
                text = 'Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.\n\n' + text
            front = '---\n' + f'title: {json.dumps(page_title, ensure_ascii=False)}\nsidebar_label: {json.dumps(info["label"], ensure_ascii=False)}\n' + '---\n\n'
            destination = docs / (info['name'] + '.md')
            destination.write_text(front + text)
            document = {'id': f'{slug}/{info["name"]}', 'title': page_title, 'label': info['label'], 'file': f'docs/{slug}/{info["name"]}.md', 'source': str(Path(folder) / file.relative_to(source)), 'order': info['order']}
            documents.append(document)
            # Search one entry per H2 section, with a separate intro entry.
            pieces = re.split(r'(?m)^## (.+?) \{#([^}]+)\}\s*\n', text)
            chunks = [('', '', pieces[0])]
            chunks += [(pieces[i], pieces[i+1], pieces[i+2]) for i in range(1, len(pieces), 3)]
            for heading, anchor, body in chunks:
                plain = plain_text(body)
                if not plain:
                    continue
                search.append({'subject': title, 'slug': slug, 'title': page_title, 'heading': heading, 'url': f'/docs/{slug}/{info["name"]}/' + ('#' + anchor if anchor else ''), 'text': plain})
        download = f'''---
title: "Papers and downloads"
sidebar_label: "Papers and downloads"
---

Read the papers in your browser, or save them for later. For practice programs, download and extract the complete ZIP. It keeps all supporting files together.

## Complete notes

[Download {title} notes, papers, and programs](/downloads/{slug}/complete-notes.zip)

## Syllabus and question papers

'''
        for file in files:
            if file.suffix == '.pdf':
                rel = file.relative_to(source).as_posix()
                label = 'MCA semester 3 syllabus' if file.name == 'mca-3rd-sem.pdf' else file.stem.replace('-', ' ')
                download += f'- [{label}](/downloads/{slug}/{quote(rel, safe="/")})\n'
        download += '\n## Question data\n\n'
        for file in files:
            if file.suffix in {'.csv', '.json'}:
                download += f'- [{file.name}](/downloads/{slug}/{quote(file.relative_to(source).as_posix(), safe="/")})\n'
        download += '\n## Individual practice files\n\nThe complete ZIP is best if a program reads other files. The files below are useful for reading one example.\n\n'
        for file in files:
            if 'Programs' in file.relative_to(source).parts and file.suffix != '.md':
                rel = file.relative_to(source).as_posix()
                download += f'- [{file.relative_to(source).as_posix()}](/downloads/{slug}/{quote(rel, safe="/")})\n'
        (docs / 'downloads.md').write_text(download)
        documents.append({'id': slug + '/downloads', 'title': 'Papers and downloads', 'label': 'Papers and downloads', 'file': f'docs/{slug}/downloads.md', 'order': 25})
        documents.sort(key=lambda d: (d['order'], d['id']))
        subject = {'slug': slug, 'title': title, 'short': short, 'description': description, 'documents': documents, 'sourceMarkdownCount': len(md_files), 'unitCount': sum(d['id'].split('/')[-1].startswith('unit-') for d in documents), 'pdfCount': sum(f.suffix == '.pdf' for f in files)}
        if subject['unitCount'] != 5:
            raise ValueError(f'{title} must have five unit files')
        manifest['subjects'].append(subject)
        summaries.append({k: subject[k] for k in ['slug', 'title', 'short', 'description', 'unitCount', 'pdfCount']})
    complete.close()
    (PROJECT / 'static/downloads/mca-semester-3-notes.zip').write_bytes(complete_archive.getvalue())
    (PROJECT / 'content/manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    (PROJECT / 'src/data/subjects.json').write_text(json.dumps(summaries, indent=2) + '\n')
    (PROJECT / 'static/search-index.json').write_text(json.dumps(search, ensure_ascii=False) + '\n')
    print(f'Imported {sum(s["sourceMarkdownCount"] for s in manifest["subjects"])} Markdown files, 25 units, and {manifest["wikiLinksConverted"]} wiki links.')
    print(f'Created {len(search)} search entries and 6 complete notes ZIPs.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('vault', type=Path, help='Obsidian MCA-3rd-sem directory')
    args = parser.parse_args()
    import_vault(args.vault.resolve())
