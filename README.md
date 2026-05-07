# Floors By Ferg — Website

A static marketing website for **Floors By Ferg**, a union-trained flooring installer in Whittier, CA.

**Phone:** (562) 631-9194
**Established:** 2018
**Service area:** Whittier, CA & surrounding

---

## What's in here

```
.
├── index.html          — The whole site (single page)
├── styles.css          — All styling
├── script.js           — Mobile menu, form handling, scroll reveals
├── images/             — Custom-generated flooring textures (8 files)
├── generate_textures.py— Python script that generated the floor images
├── vercel.json         — Vercel deployment config
└── .gitignore
```

The site is **plain HTML/CSS/JS** — no build step, no framework, no dependencies. Open `index.html` in any browser.

---

## Local preview

Just open `index.html` in your browser. Or, if you'd like a local server:

```bash
# Python (any version)
python3 -m http.server 8000

# Or Node
npx serve .
```

Then open <http://localhost:8000>.

---

## Deploy to GitHub + Vercel

### 1. Push to GitHub

```bash
cd floors-by-ferg
git init
git add .
git commit -m "Initial commit — Floors By Ferg site"
git branch -M main
git remote add origin https://github.com/<your-username>/floors-by-ferg.git
git push -u origin main
```

### 2. Deploy to Vercel

1. Go to <https://vercel.com/new>.
2. Click **Import Project** and pick the `floors-by-ferg` repo.
3. Vercel will detect a static site automatically — you don't need to set any framework, build command, or output directory.
4. Click **Deploy**. Done.

Every time you push to `main`, Vercel will redeploy automatically.

### Custom domain

In your Vercel project, go to **Settings → Domains** and add your domain (e.g. `floorsbyferg.com`). Vercel will give you the DNS records to add at your registrar (GoDaddy, Namecheap, etc.).

---

## Easy edits

| What you want to change | Where |
|---|---|
| Phone number | Search `(562) 631-9194` and `+15626319194` in `index.html` and `script.js` |
| Hero headline / subhead | Top of `index.html` in the `.hero` section |
| Services or descriptions | The `.services__grid` block in `index.html` |
| Story / about | The `.story` section in `index.html` |
| Colors | CSS variables at the top of `styles.css` (`--espresso`, `--brass`, etc.) |
| Replace floor photos | Drop new images into `/images/` with the same filenames, or update the `<img>` `src` attributes |

---

## Images

The flooring photos in `/images/` were procedurally generated with `generate_textures.py` (Python + Pillow). They're original, license-free, and yours to use however you like.

If you'd like to replace them with real photos of your work later, just drop new JPGs into `/images/` and keep the filenames the same — the site will pick them up automatically.

---

## Form behavior

The "Request an estimate" form opens the user's SMS app pre-filled with their info, so you receive a text at **(562) 631-9194**. No backend required.

If you'd rather receive form submissions by email later, swap in:
- [Formspree](https://formspree.io) — easiest, paste in a form `action`
- [Vercel Serverless Functions](https://vercel.com/docs/functions) — free tier, custom logic
- [Netlify Forms](https://www.netlify.com/products/forms/) — also free tier
