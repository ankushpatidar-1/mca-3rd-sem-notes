const settings = require('../site-settings.json');

function normalizeBaseUrl(value = '/') {
  const raw = String(value).trim();
  if (raw.includes('://') || /[?#\\]/.test(raw) || /(^|\/)\.\.?($|\/)/.test(raw)) {
    throw new Error('SITE_BASE_URL must be a path such as /mca-notes/, not a full URL.');
  }
  const segments = raw.split('/').filter(Boolean);
  return segments.length ? `/${segments.join('/')}/` : '/';
}

function getDeployment(env = process.env) {
  let url = settings.url;
  let baseUrl = settings.baseUrl;
  if (env.GITHUB_ACTIONS === 'true' && env.GITHUB_REPOSITORY) {
    const [owner, repository, extra] = env.GITHUB_REPOSITORY.split('/');
    if (!owner || !repository || extra) throw new Error('Invalid GITHUB_REPOSITORY.');
    url = `https://${owner.toLowerCase()}.github.io`;
    baseUrl = repository.toLowerCase() === `${owner.toLowerCase()}.github.io` ? '/' : `/${repository}/`;
  }
  if (env.SITE_URL?.trim()) url = env.SITE_URL.trim();
  if (env.SITE_BASE_URL?.trim()) baseUrl = env.SITE_BASE_URL.trim();
  const parsed = new URL(url);
  if (!['http:', 'https:'].includes(parsed.protocol) || parsed.pathname !== '/' || parsed.search || parsed.hash) {
    throw new Error('SITE_URL must be an origin such as https://yourname.github.io.');
  }
  return {url: parsed.origin, baseUrl: normalizeBaseUrl(baseUrl)};
}
module.exports = {getDeployment, normalizeBaseUrl};
