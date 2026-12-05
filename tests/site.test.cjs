const test = require('node:test');
const assert = require('node:assert/strict');
const {getDeployment, normalizeBaseUrl} = require('../config/deployment.cjs');
const {findResults, makeSnippet} = require('../src/components/search-utils.cjs');
const fs = require('node:fs');
const path = require('node:path');

test('local preview uses the domain root', () => {
  assert.deepEqual(getDeployment({}), {url: 'http://localhost:3000', baseUrl: '/'});
});
test('GitHub project and account sites have the correct paths', () => {
  assert.deepEqual(getDeployment({GITHUB_ACTIONS: 'true', GITHUB_REPOSITORY: 'Student/My-Notes'}), {url: 'https://student.github.io', baseUrl: '/My-Notes/'});
  assert.equal(getDeployment({GITHUB_ACTIONS: 'true', GITHUB_REPOSITORY: 'Student/Student.github.io'}).baseUrl, '/');
});
test('custom domains can override GitHub settings', () => {
  assert.deepEqual(getDeployment({GITHUB_ACTIONS: 'true', GITHUB_REPOSITORY: 'Student/notes', SITE_URL: 'https://notes.example.org', SITE_BASE_URL: '/'}), {url: 'https://notes.example.org', baseUrl: '/'});
  assert.equal(normalizeBaseUrl('//my-notes//'), '/my-notes/');
  assert.throws(() => normalizeBaseUrl('https://wrong.example'));
  assert.throws(() => normalizeBaseUrl('/../notes/'));
  assert.throws(() => getDeployment({SITE_URL: 'https://example.org/notes'}));
});
const index = JSON.parse(fs.readFileSync(path.join(__dirname, '../static/search-index.json')));
test('real notes can be searched and filtered by subject', () => {
  const results = findResults(index, 'savepoint', 'advanced-dbms');
  assert(results.length > 0);
  assert(results.every(r => r.slug === 'advanced-dbms'));
  assert(results.some(r => r.url.includes('/unit-3/')));
  assert(findResults(index, 'apriori', 'data-mining').some(r => r.url.includes('/unit-4/')));
});
test('empty and unknown searches return no results', () => {
  assert.deepEqual(findResults(index, '   '), []);
  assert.deepEqual(findResults(index, 'qzxvnonexistentword'), []);
  assert.deepEqual(findResults(index, '!!!'), []);
});
test('search ranking prefers a matching heading and shows context', () => {
  const fixture = [
    {title: 'Basics', heading: 'Other', text: 'A savepoint is useful.', slug: 'x', url: '/a'},
    {title: 'Transactions', heading: 'Savepoints', text: 'Partial rollback.', slug: 'x', url: '/b'},
  ];
  assert.equal(findResults(fixture, 'savepoint')[0].url, '/b');
  assert(makeSnippet('A'.repeat(300) + ' savepoint lets us undo part of a transaction', 'savepoint').includes('savepoint'));
});
