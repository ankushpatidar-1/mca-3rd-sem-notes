function words(query) {
  return [...new Set(query.toLowerCase().match(/[\p{L}\p{N}]+/gu) || [])].slice(0, 12);
}
function findResults(index, query, subject = '') {
  const terms = words(query);
  if (!terms.length) return [];
  return index.filter(entry => !subject || entry.slug === subject)
    .map(entry => {
      const title = `${entry.title} ${entry.heading}`.toLowerCase();
      const body = entry.text.toLowerCase();
      if (!terms.every(term => title.includes(term) || body.includes(term))) return null;
      const score = terms.reduce((n, term) => n + (title.includes(term) ? 8 : 0) + (body.includes(term) ? 1 : 0), 0);
      return {...entry, score};
    }).filter(Boolean).sort((a, b) => b.score - a.score || a.url.localeCompare(b.url)).slice(0, 30);
}
function makeSnippet(text, query, maxLength = 210) {
  const terms = words(query);
  const lower = text.toLowerCase();
  const positions = terms.map(term => lower.indexOf(term)).filter(n => n >= 0);
  const start = Math.max(0, (positions.length ? Math.min(...positions) : 0) - 45);
  return (start ? '…' : '') + text.slice(start, start + maxLength) + (start + maxLength < text.length ? '…' : '');
}
module.exports = {findResults, makeSnippet};
