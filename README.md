# MediaJel for Channel Partners

A static landing page for agencies, media companies, and technology partners interested in MediaJel's white-label advertising infrastructure.

## Preview

Open `index.html` directly in a browser. No installation, build step, framework, backend, or external runtime assets are required.

```bash
open index.html
```

## Files

- `index.html` — page content and responsive styles
- `assets/` — official MediaJel SVG branding
- `.github/workflows/pages.yml` — GitHub Pages deployment

## Sales CTA

The three partner-call buttons currently open a prefilled email to `hello@mediajel.com`. Replace their `mailto:` links with the preferred scheduling URL when it is available.

## Static hosting

The site deploys to GitHub Pages on every push to `main`. It can also be uploaded to any static S3 website directory:

```bash
aws s3 sync . s3://YOUR-BUCKET/channel-partner/ --exclude ".github/*" --exclude "README.md"
```
