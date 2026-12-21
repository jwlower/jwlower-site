# jwlower.ca

Personal site and tutoring page. Plain HTML, hosted on GitHub Pages.

## Go live
1. Buy jwlower.ca (and optionally jwlower.com).
2. Push this folder to a GitHub repo named `jwlower.github.io` (or any name).
3. Repo Settings > Pages: deploy from branch `main`, folder `/`.
4. At your registrar, add DNS records:
   - `A` records for `@` pointing to 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `CNAME` for `www` pointing to `jwlower.github.io`
5. Back in Settings > Pages, set the custom domain to `jwlower.ca` and tick "Enforce HTTPS" once it's available.

## Edit
Rates, subjects and projects are arrays near the bottom of `index.html`.

Put your headshot at `img/jacob.jpg` (portrait, about 480 x 600 px). It shows on the home and About pages.
