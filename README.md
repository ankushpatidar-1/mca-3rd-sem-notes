# MCA Semester 3 study website

A Docusaurus website made from the five subjects in the MCA-3rd-sem Obsidian folder. The notes use simple English and keep the unit order, worked examples, and question counts.

The project includes:

- Python, Artificial Intelligence, Machine Learning, Data Mining, and Advanced DBMS.
- 25 unit files and 72 reading pages, including the study guide, videos, content sources, and downloads.
- A subject menu, page contents, dark mode, and a layout for phones.
- Search across the notes, with a subject filter.
- Question papers, syllabus PDFs, practice files, and complete notes ZIPs.
- GitHub Actions that build, check, and publish the website to GitHub Pages.

## Put the project in your Obsidian folder

Extract `mca-notes-website.zip` inside:

```text
/home/ankush/Desktop/Obsidian/MCA-3rd-sem/
```

It creates `mca-notes-website`. The five existing subject folders stay separate. The website has its own copies of the notes.

The delivery session could not create the target directory because its filesystem was read-only. The completed project and ZIP are saved in the writable old-papers Python workspace. Extracting the ZIP on your computer puts it in the requested place.

## Push and host on GitHub

Read [GITHUB-SETUP.md](GITHUB-SETUP.md). It gives the full steps in simple English. The GitHub workflow gets your username and repository name automatically.

## Open a local preview

Use Node.js 22. Open a terminal in the project folder, then run:

```bash
npm install
npm run start
```

Open the local address shown in the terminal, usually `http://localhost:3000`.

## Check and build

```bash
npm run check
npm test
npm run build
node scripts/check-build.mjs
npm run serve
```

The content checks and tests need only Node.js. The full website build needs the packages from `npm install`. The package versions are recorded in `package.json`.

The first successful install creates `package-lock.json`. Commit that file so later GitHub builds use `npm ci`. The supplied workflow also supports the initial project before that lockfile exists.

Search data is rebuilt when you check, start, or build the project. Editing a note and pushing it updates both its page and its search entry on the next successful GitHub build.

## Edit a note

The website notes are under `docs`. For example:

```text
docs/python/unit-1.md
docs/artificial-intelligence/unit-1.md
docs/machine-learning/unit-1.md
docs/data-mining/unit-1.md
docs/advanced-dbms/unit-1.md
```

Keep the opening `---` settings and the `{#heading-id}` parts on headings. They keep page names and links stable. Use normal Markdown links such as `[Unit 1](./unit-1.md)`.

The `docs` copies are the website content. Changes in the original Obsidian subject folders are not copied automatically.

## Content source updates

[Content sources](docs/content-sources.md) lists the answers partly rewritten using eStudyHindi and the answers kept. The rewritten parts use original, simple English and link to the matching articles. Programs, worked questions, and question counts stay with the answers.

The detailed review is in `content/source-review.json`. Some source pages could only be read through article text in search results; the review records that limit. It does not claim that a kept topic is missing from the whole source website.

The five subject ZIPs and combined ZIP include the reviewed notes and source lists. Later changes to website pages do not automatically update these ZIPs.

## Import updated Obsidian notes

If you want to replace the website copies with your latest vault notes, run:

```bash
python3 scripts/import-notes.py '/home/ankush/Desktop/Obsidian/MCA-3rd-sem'
npm run check
npm test
```

The import reads only the five named subject folders. It never edits the source notes. It regenerates the converted pages, copied downloads, notes ZIPs, menu manifest, and search data. It overwrites the generated copies for matching notes, including the reviewed content. Save and restore your website edits before using it. Rebuild the ZIPs separately if they should include those restored edits.

For a new source note with a new name, the importer adds a menu entry. If you delete or rename a source note, remove any stale website copy from `docs` after reimporting, then run the content checks.

## Important project files

| File or folder | Purpose |
| --- | --- |
| `docs/` | Reading pages |
| `static/downloads/` | PDFs, practice files, and notes ZIPs |
| `src/pages/` | Home and search pages |
| `src/css/custom.css` | Colors, spacing, phone and print layout |
| `site-settings.json` | Website name and local/default URL |
| `config/deployment.cjs` | GitHub Pages URL and subfolder rules |
| `.github/workflows/deploy.yml` | Build and publish steps |
| `scripts/` | Import, search, content, and built-page checks |

## Verification at delivery

The content checks, search and URL tests, download ZIPs, and complete Docusaurus build passed locally. The production build was checked using the GitHub Pages repository path. The GitHub workflow repeats the build and built-page checks before publishing.

The website has not been pushed to GitHub or hosted by the delivery agent.

## References

The setup follows the [Docusaurus installation guide](https://docusaurus.io/docs/installation), [Markdown links](https://docusaurus.io/docs/markdown-features/links), [asset links](https://docusaurus.io/docs/markdown-features/assets), and [deployment guide](https://docusaurus.io/docs/deployment).
