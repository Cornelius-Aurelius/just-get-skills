# Search / AI discovery checklist

The files in this repo are technically prepared for crawling and indexing at `https://skills.corneliusaurelius.com/`. Ranking and indexing are controlled by search engines, so no site can guarantee a particular ranking or instant indexation.

## After GitHub Pages is live
1. In GitHub Pages, set the custom domain to `skills.corneliusaurelius.com` and enable **Enforce HTTPS** once available.
2. In Google Search Console, use or create the Domain property for `corneliusaurelius.com`.
3. Submit `https://skills.corneliusaurelius.com/sitemap.xml`.
4. Inspect `https://skills.corneliusaurelius.com/` and request indexing.
5. Add the site to Bing Webmaster Tools and submit the same sitemap.
6. Add a normal, visible link from `https://corneliusaurelius.com/` to `https://skills.corneliusaurelius.com/`, preferably with descriptive anchor text such as **Just Get Skills — Skill-Link Engine**.
7. Add a link from the existing Just Get Skills eBook site to the Skill-Link engine. This reinforces discovery and the relationship between the sites.
8. Keep the creator wording consistent: **Just Get Skills, created by Cornelius Aurelius**.
9. Do not publish duplicate copies of the same site on multiple indexable domains. If an old copy remains online, point its canonical/redirect strategy at the preferred domain where practical.

## Included technical files
- canonical URL metadata
- `robots.txt`
- `sitemap.xml`
- `CNAME`
- Open Graph / Twitter metadata
- WebSite + WebApplication + Person JSON-LD
- exact requested favicon artwork in multiple browser/PWA sizes
- `llms.txt`
- `site-info.json`
- custom `404.html` with `noindex`
