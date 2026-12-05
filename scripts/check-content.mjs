import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'content/manifest.json')));
function walk(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(entry => entry.isDirectory() ? walk(path.join(directory, entry.name)) : [path.join(directory, entry.name)]);
}
const files = walk(path.join(root, 'docs')).filter(f => f.endsWith('.md'));
const pages = new Map(files.map(file => [path.relative(path.join(root, 'docs'), file).replaceAll(path.sep, '/').replace(/\.md$/, ''), file]));
let links = 0, anchoredLinks = 0;
function checkAnchor(file, anchor) {
  if (!anchor) return;
  const text = fs.readFileSync(file, 'utf8');
  assert(text.includes(`{#${decodeURIComponent(anchor)}}`), `Missing anchor ${anchor} in ${file}`);
  anchoredLinks++;
}
for (const file of files) {
  const text = fs.readFileSync(file, 'utf8');
  assert(text.startsWith('---\n'), `Missing front matter: ${file}`);
  assert(!text.includes('/home/ankush/'), `Local filesystem path in published page: ${file}`);
  assert((text.match(/^```/gm) || []).length % 2 === 0, `Unbalanced code fence: ${file}`);
  const body = text.replace(/```[\s\S]*?```/g, '').replace(/`[^`\n]+`/g, '');
  assert(!body.includes('[['), `Unconverted wiki link: ${file}`);
  const anchors = [...body.matchAll(/\{#([^}]+)\}/g)].map(m => m[1]);
  assert(new Set(anchors).size === anchors.length, `Duplicate heading ID: ${file}`);
  for (const match of body.matchAll(/(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)/g)) {
    const href = match[1];
    if (/^(https?:|mailto:)/.test(href)) continue;
    const [location, anchor] = href.split('#');
    if (!location) {checkAnchor(file, anchor); continue;}
    let destination;
    if (location.startsWith('/downloads/')) {
      destination = path.join(root, 'static', decodeURIComponent(location));
    } else if (location.startsWith('/docs/')) {
      const id = location.slice('/docs/'.length).replace(/\/$/, '');
      destination = pages.get(id);
    } else {
      destination = path.resolve(path.dirname(file), decodeURIComponent(location));
    }
    assert(destination && fs.existsSync(destination) && fs.statSync(destination).isFile(), `Broken link in ${file}: ${href}`);
    if (anchor && destination.endsWith('.md')) checkAnchor(destination, anchor);
    links++;
  }
}
assert.equal(manifest.subjects.length, 5);
let unitCount = 0;
for (const subject of manifest.subjects) {
  assert.equal(subject.unitCount, 5);
  unitCount += subject.unitCount;
  for (const doc of subject.documents) assert(pages.has(doc.id), `Sidebar has missing page: ${doc.id}`);
  assert(fs.existsSync(path.join(root, 'static/downloads', subject.slug, 'complete-notes.zip')));
}
for (const asset of manifest.assets) {
  const file = path.join(root, 'static', asset.path);
  assert.equal(crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'), asset.sha256, `Download changed unexpectedly: ${asset.path}`);
}
const search = JSON.parse(fs.readFileSync(path.join(root, 'static/search-index.json')));
const seen = new Set();
for (const result of search) {
  assert(!seen.has(result.url), `Duplicate search URL: ${result.url}`);
  seen.add(result.url);
  const [location, anchor] = result.url.split('#');
  const page = pages.get(location.replace(/^\/docs\//, '').replace(/\/$/, ''));
  assert(page, `Search points to missing page: ${result.url}`);
  checkAnchor(page, anchor);
  assert(result.text.trim(), `Empty search entry: ${result.url}`);
}
console.log(`Content check passed: ${files.length} pages, ${unitCount} units, ${links} local links, ${manifest.assets.length} file checks, and ${search.length} search entries.`);
console.log(`Verified ${anchoredLinks} heading links, including search results.`);
