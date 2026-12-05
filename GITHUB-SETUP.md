# Put your study website on GitHub

You will upload the project. GitHub Actions will build it. GitHub Pages will show it online.

## 1. Copy the finished project

Extract `mca-notes-website.zip` inside your Obsidian `MCA-3rd-sem` folder. Open the new `mca-notes-website` folder. You should see `package.json`, `docs`, `src`, and the hidden `.github` folder.

## 2. Create a GitHub repository

Sign in to GitHub. Create an empty public repository. A simple name is `mca-notes`. Leave the options for adding a README, license, and .gitignore unchecked, because the local project already has its files.

The repository name can be different. Use its actual address in the command below.

## 3. Enable GitHub Pages

In that repository:

1. Open **Settings**.
2. Open **Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.

If your organization restricts Actions or Pages, an administrator may need to enable them.

## 4. Push the project

Open a terminal in:

```text
/home/ankush/Desktop/Obsidian/MCA-3rd-sem/mca-notes-website
```

For this new project, run these commands. Replace `YOUR_USERNAME` and `mca-notes` with your actual GitHub username and repository name.

```bash
git init -b main
git add .
git commit -m "Add MCA semester 3 study website"
git remote add origin https://github.com/YOUR_USERNAME/mca-notes.git
git push -u origin main
```

Use your normal GitHub authentication method when Git asks. Push the project contents at the repository root. `package.json` and `.github/workflows/deploy.yml` must be at the top level, not inside an extra nested project folder.

If you are copying into an existing Git repository, use that repository's existing setup instead of running `git init` and adding `origin` again.

## 5. Wait for the website

Open the repository's **Actions** tab. Open **Build and publish notes**.

The workflow checks the content, installs packages, builds the pages, checks the built links, and publishes the site. When it finishes successfully, open the website link shown by the deploy job or under **Settings → Pages**.

For a repository named `mca-notes`, the normal address is:

```text
https://YOUR_USERNAME.github.io/mca-notes/
```

The config reads your username and repository name from GitHub Actions. It handles both a normal project repository and a repository named `YOUR_USERNAME.github.io`.

## Later updates

Edit the Markdown files under `docs`, then push:

```bash
git add .
git commit -m "Update study notes"
git push
```

A new workflow run rebuilds the pages and search data. If a build fails, open its first failed step to read the error. Fix the file and push again.

To publish changes from the original Obsidian notes, use the import command described in the README before committing.

## Optional local preview

Install Node.js 22, then open a terminal in the project folder:

```bash
npm install
npm run check
npm test
npm run build
node scripts/check-build.mjs
npm run serve
```

The first successful install creates `package-lock.json`. Include it in your next commit. The workflow then uses that lockfile for repeatable installs.

## If something does not work

| Problem | What to check |
| --- | --- |
| No workflow appears | Check that `.github/workflows/deploy.yml` is at the repository root and that you pushed to `main`. |
| Pages deployment fails | Check Settings → Pages → Source → GitHub Actions. Check that Actions are allowed for the repository. |
| Install fails with `ENOTFOUND` | The machine cannot reach npm. Check its internet or DNS settings, then retry. |
| A content check reports a missing file | Follow the file and link named in the error. Restore it or correct the link. |
| Pages shows an old version | Wait for the latest successful Actions run, then refresh the page. |
| A custom domain has wrong paths | Set the optional variables below, then rerun the workflow. |

## Optional custom domain or another host

Normal GitHub Pages hosting needs no URL edits. For a custom domain, set repository Actions variables under **Settings → Secrets and variables → Actions → Variables**:

```text
SITE_URL=https://notes.example.com
SITE_BASE_URL=/
```

`SITE_URL` is just the origin. `SITE_BASE_URL` is a path starting and ending with `/`. Configure the custom domain in GitHub Pages too. For another host, set these environment variables during its build, or edit the defaults in `site-settings.json`.

GitHub's [Pages publishing guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and the [Docusaurus deployment guide](https://docusaurus.io/docs/deployment) explain the hosting settings.
