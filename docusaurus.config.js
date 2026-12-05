const {getDeployment} = require('./config/deployment.cjs');
const settings = require('./site-settings.json');
const subjects = require('./src/data/subjects.json');

module.exports = {
  title: settings.title,
  tagline: settings.tagline,
  favicon: 'img/book.svg',
  ...getDeployment(),
  trailingSlash: true,
  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  onDuplicateRoutes: 'throw',
  markdown: {
    format: 'md',
    hooks: {onBrokenMarkdownLinks: 'throw', onBrokenMarkdownImages: 'throw'},
  },
  i18n: {defaultLocale: 'en', locales: ['en']},
  presets: [
    ['classic', {
      docs: {
        sidebarPath: require.resolve('./sidebars.js'),
        showLastUpdateAuthor: false,
        showLastUpdateTime: false,
      },
      blog: false,
      theme: {customCss: require.resolve('./src/css/custom.css')},
      sitemap: {changefreq: 'monthly', priority: 0.5},
    }],
  ],
  themeConfig: {
    colorMode: {defaultMode: 'light', respectPrefersColorScheme: true},
    navbar: {
      title: 'MCA / 3',
      logo: {alt: 'Open book', src: 'img/book.svg'},
      items: [
        {type: 'dropdown', label: 'Subjects', position: 'left', items: subjects.map(s => ({label: s.title, to: `/docs/${s.slug}/start-here/`}))},
        {label: 'Study guide', to: '/docs/study-guide/', position: 'left'},
        {label: 'Concept videos', to: '/docs/youtube-guide/', position: 'left'},
        {label: 'Search notes', to: '/search/', position: 'right'},
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {title: 'Study', items: [{label: 'All subjects', to: '/'}, {label: 'How to prepare', to: '/docs/study-guide/'}]},
        {title: 'Find a topic', items: [{label: 'Search notes', to: '/search/'}, {label: 'About these notes', to: '/docs/about/'}]},
      ],
      copyright: 'MCA Semester 3 · Notes in simple English',
    },
    prism: {additionalLanguages: ['python', 'lisp', 'sql', 'bash', 'json']},
    tableOfContents: {minHeadingLevel: 2, maxHeadingLevel: 3},
  },
};
