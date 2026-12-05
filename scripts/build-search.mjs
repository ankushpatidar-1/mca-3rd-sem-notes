import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const subjects = JSON.parse(fs.readFileSync(path.join(root, 'src/data/subjects.json')));
function walk(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(entry => entry.isDirectory() ? walk(path.join(directory, entry.name)) : [path.join(directory, entry.name)]);
}
function plain(text) {
  return text.replace(/\{#[^}]+\}/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/```[^\n]*/g, ' ').replace(/[#*`|>]/g, ' ').replace(/\s+/g, ' ').trim();
}
const index = [];
for (const file of walk(path.join(root, 'docs')).filter(f => f.endsWith('.md'))) {
  const raw = fs.readFileSync(file, 'utf8');
  const id = path.relative(path.join(root, 'docs'), file).replaceAll(path.sep, '/').replace(/\.md$/, '');
  const subject = subjects.find(s => id.startsWith(s.slug + '/'));
  const titleLine = raw.match(/^title: (.+)$/m);
  const title = titleLine ? JSON.parse(titleLine[1]) : id;
  const text = raw.replace(/^---\n[\s\S]*?\n---\n/, '').trim();
  const parts = text.split(/^## (.+?) \{#([^}]+)\}\s*\n/m);
  const chunks = [['', '', parts[0]]];
  for (let i = 1; i < parts.length; i += 3) chunks.push([parts[i], parts[i+1], parts[i+2]]);
  for (const [heading, anchor, body] of chunks) {
    const content = plain(body);
    if (!content) continue;
    index.push({subject: subject?.title || 'Study guide', slug: subject?.slug || '', title, heading, url: `/docs/${id}/` + (anchor ? '#' + anchor : ''), text: content});
  }
}
fs.writeFileSync(path.join(root, 'static/search-index.json'), JSON.stringify(index) + '\n');
console.log(`Search index updated: ${index.length} sections.`);
