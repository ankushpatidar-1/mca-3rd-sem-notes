const manifest = require('./content/manifest.json');
module.exports = {
  notes: [
    'study-guide',
    'youtube-guide',
    'content-sources',
    ...manifest.subjects.map(s => ({
      type: 'category',
      label: s.title,
      collapsed: true,
      link: {type: 'doc', id: `${s.slug}/start-here`},
      items: s.documents.filter(d => d.id !== `${s.slug}/start-here`).map(d => d.id),
    })),
    'about',
  ],
};
