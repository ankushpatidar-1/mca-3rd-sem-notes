import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import subjects from '../data/subjects.json';
import searchTools from '../components/search-utils.cjs';

export default function SearchPage() {
  const indexUrl = useBaseUrl('/search-index.json');
  const [index, setIndex] = useState([]);
  const [query, setQuery] = useState('');
  const [subject, setSubject] = useState('');
  const [status, setStatus] = useState('loading');
  useEffect(() => {
    const controller = new AbortController();
    fetch(indexUrl, {signal: controller.signal})
      .then(response => {if (!response.ok) throw new Error('Index unavailable'); return response.json();})
      .then(data => {setIndex(data); setStatus('ready');})
      .catch(error => {if (error.name !== 'AbortError') setStatus('error');});
    return () => controller.abort();
  }, [indexUrl]);
  const results = useMemo(() => searchTools.findResults(index, query, subject), [index, query, subject]);
  return (
    <Layout title="Search notes" description="Find topics, questions, and word meanings in all five MCA subjects.">
      <main className="container search-page">
        <p className="eyebrow">Find a topic</p><h1>Search your notes</h1>
        <p>Try “Apriori”, “savepoint”, “Python list”, or “Bayes”. Use simple words from the topic.</p>
        <div className="search-controls">
          <div><label htmlFor="note-query">Topic or word</label><input id="note-query" type="search" value={query} onChange={event => setQuery(event.target.value)} placeholder="What do you want to study?" autoComplete="off" /></div>
          <div><label htmlFor="note-subject">Subject</label><select id="note-subject" value={subject} onChange={event => setSubject(event.target.value)}><option value="">All subjects</option>{subjects.map(s => <option key={s.slug} value={s.slug}>{s.title}</option>)}</select></div>
        </div>
        <div aria-live="polite" className="search-status">
          {status === 'loading' && 'Loading notes for search…'}
          {status === 'error' && 'The search data could not load. Refresh this page, or use the Subjects menu.'}
          {status === 'ready' && !query.trim() && 'Enter a topic above to begin.'}
          {status === 'ready' && query.trim() && (results.length ? `${results.length} matching sections${results.length === 30 ? ' (showing the first 30)' : ''}.` : 'No matching section. Try fewer words or choose All subjects.')}
        </div>
        <ol className="search-results">
          {status === 'ready' && results.map(result => <li key={result.url}><p className="search-subject">{result.subject}</p><h2><Link to={result.url}>{result.heading || result.title}</Link></h2><p className="search-page-name">{result.title}</p><p>{searchTools.makeSnippet(result.text, query)}</p></li>)}
        </ol>
      </main>
    </Layout>
  );
}
