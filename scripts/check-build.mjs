import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require = createRequire(import.meta.url);
const {getDeployment} = require('../config/deployment.cjs');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const build = path.join(root, 'build');
const {url, baseUrl} = getDeployment();
assert(fs.existsSync(path.join(build, 'index.html')), 'Run npm run build first.');
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'content/manifest.json')));
const ids = ['study-guide', 'youtube-guide', 'content-sources', 'about', ...manifest.subjects.flatMap(s => s.documents.map(d => d.id))];
for (const id of ids) assert(fs.existsSync(path.join(build, 'docs', id, 'index.html')), `Missing built page: ${id}`);
assert(fs.existsSync(path.join(build, 'search/index.html')), 'Search page was not built.');
assert(fs.existsSync(path.join(build, 'search-index.json')), 'Search data was not copied.');
let checked = 0;
function walk(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(e => e.isDirectory() ? walk(path.join(directory, e.name)) : [path.join(directory, e.name)]);
}
for (const file of walk(build).filter(f => f.endsWith('.html') && !f.endsWith('404.html'))) {
  const html = fs.readFileSync(file, 'utf8');
  const fileRoute = path.relative(build, file).replaceAll(path.sep, '/');
  const pageUrl = new URL(baseUrl + fileRoute.replace(/index\.html$/, ''), url);
  for (const match of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    const raw = match[1].replaceAll('&amp;', '&');
    if (/^(?:mailto:|tel:|data:|javascript:|#)/.test(raw)) continue;
    const resolved = new URL(raw, pageUrl);
    if (resolved.origin !== url) continue;
    assert(resolved.pathname.startsWith(baseUrl), `Link lost the GitHub Pages path: ${raw} in ${file}`);
    const relative = decodeURIComponent(resolved.pathname.slice(baseUrl.length));
    const target = path.resolve(build, relative || '.');
    const exists = fs.existsSync(target) || fs.existsSync(path.join(target, 'index.html')) || fs.existsSync(target + '.html');
    assert(exists, `Broken built link: ${raw} in ${file}`);
    checked++;
  }
}
console.log(`Built page check passed: ${ids.length + 2} main routes and ${checked} local URLs under ${baseUrl}.`);
