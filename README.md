# Just Get Skills — skills.corneliusaurelius.com

This folder is ready to upload directly to the **root of a new GitHub repository** and publish with GitHub Pages at:

**https://skills.corneliusaurelius.com/**

## 1. Upload
Upload every file in this folder to the repository root. Keep the filenames exactly as supplied.

## 2. Enable GitHub Pages
In the repository go to **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, select the default branch (normally `main`) and the **/(root)** folder, then save.

## 3. Connect the custom domain
In **Settings → Pages → Custom domain**, enter:

`skills.corneliusaurelius.com`

Save it. The included uppercase `CNAME` file contains the same hostname.

## 4. Namecheap DNS
In **Namecheap → corneliusaurelius.com → Advanced DNS → Host Records**, add:

- Type: **CNAME Record**
- Host: **skills**
- Value: **cornelius-aurelius.github.io**
- TTL: **Automatic**

Do **not** add an A record for `skills`, and do not change the existing `@`/root records just for this subdomain. Remove any other record that already uses the exact host `skills` before adding the CNAME.

## 5. HTTPS
After GitHub's DNS check succeeds and the certificate is issued, enable **Enforce HTTPS** in **Settings → Pages**. Certificate provisioning can take a little while after DNS changes.

## 6. Search indexing
This package already includes:

- `robots.txt` allowing crawling
- `sitemap.xml` for the production URL
- canonical URL set to `https://skills.corneliusaurelius.com/`
- Open Graph and Twitter metadata using the production domain
- WebApplication structured data using the production domain
- `CNAME` for GitHub Pages

After the site is live, add or use the **Google Search Console Domain property for `corneliusaurelius.com`**. A Domain property covers its subdomains, including `skills.corneliusaurelius.com`. Submit:

`https://skills.corneliusaurelius.com/sitemap.xml`

Then inspect `https://skills.corneliusaurelius.com/` in Search Console and request indexing. You can also submit/import the site in Bing Webmaster Tools.

## 7. Validate locally
Run:

`python validate.py`

Expected core counts:

- 12,840 canonical skills
- 19,059 materialised explicit Skill-Links

The runtime remains local/static; no server database is required.


## 8. Favicon and search/entity optimisation
This build uses the exact supplied `LOGO 1.png` artwork as the primary favicon (`favicon.png`), with browser/PWA derivatives generated only by scaling the same artwork. It also includes stronger creator/entity metadata for **Cornelius Aurelius**, WebSite/WebApplication/Person JSON-LD, `llms.txt`, `site-info.json`, a custom noindex 404 page, and a post-launch search checklist.

See `SEO_INDEXING_CHECKLIST.md` after deployment.
