# Shri Menakshi Sundaram V — portfolio

Personal portfolio and resume site, hosted on GitHub Pages:
**https://shri0777.github.io/My-Portfolio/**

Plain HTML, CSS and JavaScript. No framework, no build tools to install.
The layout and motion follow the Iris Vale CV template; colours are light paper and navy.

## Pages

| Path | Page |
| --- | --- |
| `/` | Home: hero, journey, number strip, project cards, about, how I work |
| `/journey/` | Education, projects and courses |
| `/projects/` | All projects |
| `/projects/<name>/` | One page per project |
| `/writing/` | Learning-in-public notes (coming soon) |
| `/about/` | The longer story |
| `/resume/` | One-page resume, printable to A4 |
| `/404.html` | Not-found page |

## Editing

All text lives in `build.py`. Change it there, then regenerate the pages:

```bash
python3 build.py
```

That rewrites every `index.html`, `404.html`, `sitemap.xml` and `robots.txt`.
Styles are in `assets/css/site.css`, interactions in `assets/js/site.js`.

To preview locally:

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

## Resume PDF

`assets/Shri-Menakshi-Sundaram-V-Resume.pdf` is the `/resume/` page printed to A4.
After changing the resume, open `/resume/`, click **Print / Save as PDF**, and save over that file.

## Images

- `assets/img/portrait-*.webp` — portrait photo.
- `assets/img/aca-*`, `findit-*` — screenshots of the real apps running locally with sample data.
- `assets/img/hd-*` — charts from the Heart Disease Prediction repo's own report.
- `assets/img/work-*`, `contact.webp` — atmosphere images generated with Higgsfield (no people, no text).
- `assets/img/og-image.jpg` — the link preview image.

## Numbers on the site

Every number comes from a public repo:

| Number | Source |
| --- | --- |
| 409 tests | `def test_` functions in AI Content Automater on GitHub |
| 38 tests | FindIt test suite (`python manage.py test`) |
| 21 tests | Heart Disease Prediction test suite (`pytest`) |
| 468 tests | the three above added together |
| 0.967 ROC-AUC, 91.8% accuracy | `reports/model_metrics.csv` in Heart Disease Prediction |
