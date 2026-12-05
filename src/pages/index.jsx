import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import subjects from '../data/subjects.json';

export default function Home() {
  return (
    <Layout title="Study notes in simple English" description="MCA semester 3 notes, important questions, unit-wise answers, and old papers in simple English.">
      <main>
        <section className="study-hero">
          <div className="container hero-grid">
            <div>
              <p className="eyebrow">MCA · Semester 3</p>
              <h1>Clear notes.<br /><span>One unit at a time.</span></h1>
              <p className="hero-description">Read the meaning. Work the example. Write the answer. Prepare for your exam with simple English and a clear study order.</p>
              <div className="hero-actions">
                <a className="button button--primary button--lg" href="#subjects">Choose a subject</a>
                <Link className="button button--outline button--primary button--lg" to="/docs/study-guide/">How to prepare</Link>
              </div>
              <p className="hero-meta">5 subjects <span>·</span> 25 units <span>·</span> Notes, papers, and practice</p>
            </div>
            <aside className="study-card" aria-label="A simple study routine">
              <p className="eyebrow">Your next study session</p>
              <h2>Start small. Learn clearly.</h2>
              <ol>
                <li><strong>Choose one topic</strong><span>Use the old-paper counts to pick a starting point.</span></li>
                <li><strong>Understand the example</strong><span>Draw it or solve it yourself.</span></li>
                <li><strong>Write it once</strong><span>Use your own short, clear sentences.</span></li>
              </ol>
              <Link to="/search/">Find a topic in the notes</Link>
            </aside>
          </div>
        </section>
        <section className="container subject-section" id="subjects" aria-labelledby="subjects-heading">
          <div className="section-intro"><div><p className="eyebrow">Your subjects</p><h2 id="subjects-heading">Where would you like to start?</h2></div><p>Each subject has unit notes, repeat counts, easy word meanings, and a revision checklist.</p></div>
          <div className="subject-grid">
            {subjects.map(subject => (
              <article className="subject-card" key={subject.slug}>
                <span className="subject-mark" aria-hidden="true">{subject.short}</span>
                <h3><Link to={`/docs/${subject.slug}/start-here/`}>{subject.title}</Link></h3>
                <p>{subject.description}</p>
                <div className="subject-card-links"><Link to={`/docs/${subject.slug}/important-topics/`}>Important topics</Link><Link to={`/docs/${subject.slug}/downloads/`}>Papers and downloads</Link></div>
              </article>
            ))}
          </div>
        </section>
        <section className="container revision-banner">
          <div><p className="eyebrow">Before you begin</p><h2>Learn the idea first.</h2><p>Use the technical word when the exam asks for it. Then explain it with a simple meaning and a small example.</p></div>
          <Link className="button button--primary" to="/docs/study-guide/">Read the study guide</Link>
        </section>
      </main>
    </Layout>
  );
}
