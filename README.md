# Morphly Core — Cloud Manim Rendering Pipeline

> [!TIP]
> **Live Deployed App:** **[https://morphly-app-production-front.up.railway.app/](https://morphly-app-production-front.up.railway.app/)**
>
> **App Repository (Frontend & Backend):** [`DivyeC/Morphly-app`](https://github.com/DivyeC/Morphly-app)

This repository serves as the **cloud rendering worker and artifact store** for **Morphly**, an AI-powered mathematical animation studio.

## How It Works

1. The Morphly backend (`DivyeC/Morphly-app`) commits generated Manim Community Edition scripts to `generated/job_<timestamp>_<id>.py` on `main`.
2. It dispatches [`.github/workflows/render-manim.yml`](.github/workflows/render-manim.yml) with `source_file`, `scene_names` (`Main`), and optional `render_args` (`-ql`, `-qm`, `-qh`).
3. GitHub Actions renders the MP4 using `pavelzw/manim_community_renderer`, saves `public/videos/<jobId>.mp4` (plus `latest.mp4`), rotates `gh-pages` to retain the latest 10 job videos, and uploads a 1-day workflow artifact.
4. The Morphly backend fetches `videos/<jobId>.mp4` from `gh-pages` and streams it to the web studio.
