# Xitao Packaging Website

Static bilingual website for Xitao Packaging, deployed through Vercel.

## Structure

- English pages are stored in the repository root.
- Russian pages are stored in `ru/`.
- Shared styles and scripts are stored in `assets/`.
- Four production videos are stored in `assets/video/`.
- `sitemap.xml`, `robots.txt` and custom `404.html` pages are included.

## Local preview

```powershell
python -m http.server 8765
```

Open `http://127.0.0.1:8765/`.

## Deployment

Vercel is connected to the `main` branch. A push to `main` triggers a production deployment automatically.

The repository is a static site: no build command or output directory is required.

## Business contact

`xitaoqyh@gmail.com`
