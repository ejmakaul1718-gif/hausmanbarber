# Deploying this site to Netlify

This repository is a static site (HTML/CSS/JS). You can deploy it to Netlify either manually using the Netlify CLI or via GitHub Actions.

Prerequisites
- Node.js and npm (for the CLI or CI step)
- A Netlify account

Manual (CLI) deploy

1. Install Netlify CLI:

```bash
npm install -g netlify-cli
```

2. Login to Netlify:

```bash
netlify login
```

3a. Initialize and link a site (interactive):

```bash
cd path/to/repo
netlify init
```

3b. Or deploy directly to an existing site (non-interactive):

```bash
netlify deploy --dir=. --prod --site=<NETLIFY_SITE_ID>
```

Find your `NETLIFY_SITE_ID` in your Site settings → Site information.

CI: GitHub Actions

This repo includes `.github/workflows/netlify-deploy.yml` which installs the Netlify CLI and runs a production deploy on pushes to `main` or `master`.

To enable it:

1. Create a Personal Access Token on Netlify: https://app.netlify.com/user/applications#personal-access-tokens
2. In your GitHub repo settings, under `Secrets` → `Actions`, add two repository secrets:
   - `NETLIFY_AUTH_TOKEN` — the token from Netlify
   - `NETLIFY_SITE_ID` — your site's ID (Site settings → Site information)

Push to `main` (or `master`) to trigger the workflow and deploy.

Notes
- The `netlify.toml` file in the repo sets the publish directory to the repository root.
- If you prefer a different CI action, you can replace the workflow with your preferred action.
