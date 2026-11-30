# Prithbey Raj Dey — academic website

## Publish on GitHub Pages (one time, about 10 minutes)
1. Create a free GitHub account at github.com (for example, username `prithbey`).
2. Create a new **public** repository named exactly `prithbey.github.io`
   (replace prithbey with your GitHub username).
3. Click **Add file → Upload files**, drag in everything from this folder
   (index.html, research-plan-x7k2q9.html, robots.txt, sitemap.xml, and the assets folder), then **Commit changes**.
4. Go to **Settings → Pages**: Source = "Deploy from a branch", Branch = `main`, folder `/ (root)`, Save.
5. After 1–2 minutes your site is live at `https://prithbey.github.io`.
6. In robots.txt and sitemap.xml, replace `prithbey` with your username.
7. Optional: submit the site to Google Search Console so it is found faster.

## Your photo
Save a professional headshot as `assets/photo.jpg` (portrait, about 800×1000 px) and upload it. The "PRD" monogram disappears automatically.

## Hidden research plan
- Private link: `https://prithbey.github.io/research-plan-x7k2q9.html`
- It is not linked anywhere on the site and tells search engines not to index it.
- Its content is encrypted; it opens only with the access code.
- One-click link that includes the code (send only to people you trust):
  `https://prithbey.github.io/research-plan-x7k2q9.html#ACCESSCODE`

## Live Google Scholar citations
Google Scholar has no public API and blocks requests from web pages, so the count is kept up to date by a small GitHub Action:
- `.github/workflows/update-citations.yml` runs every Monday (or on demand: **Actions → Update Google Scholar citations → Run workflow**).
- It reads your Scholar profile and saves the count to `citations.json`; the site shows that number with an "as of" date.
- If Scholar blocks the request on some week, the previous number is kept.
- After uploading, open **Settings → Actions → General** and make sure workflows are allowed to run.
- Note: the `.github` folder is hidden on some computers; upload it too (drag the whole folder, or create the file in GitHub with "Add file → Create new file" and the path `.github/workflows/update-citations.yml`).
