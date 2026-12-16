# MediaJel for Channel Partners

![MediaJel Engineering white-label programmatic advertising for regulated businesses](assets/social-preview.png)

A landing page for channel partners serving regulated businesses with a white-label platform, compliance-aware managed display through MediaJel’s DSP, and included view-through attribution. The page also clarifies the customer-facing capabilities that distinguish channel partners from referral partners and routes agencies interested in referrals to MediaJel.com.

**[Visit the live site](https://mediajel.github.io/channel-partner-landing/)**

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

The three partner-call buttons currently open a prefilled email to `hello@mediajel.com` with the subject `Managed display partner call`. Replace their `mailto:` links with the preferred scheduling URL when it is available.

## Static hosting

The site deploys to GitHub Pages on every push to `main`. It can also be uploaded to any static S3 website directory:

```bash
aws s3 sync . s3://YOUR-BUCKET/channel-partner/ --exclude ".github/*" --exclude "README.md"
```
