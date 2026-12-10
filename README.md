# Aseprite CI build (Linux x86_64)

Builds [Aseprite](https://github.com/aseprite/aseprite) on GitHub Actions and
publishes a ready-to-run tarball as a workflow artifact. Nothing is compiled on
the local machine.

The build runs on `ubuntu-24.04` (glibc 2.39), so the resulting binary runs on
this machine's Fedora 45 (glibc 2.44) and any newer distro.

## Run it

1. Open the **Actions** tab of this repository.
2. Select **Build Aseprite (Linux x86_64)** → **Run workflow**.
3. Wait for the job to finish (usually 10–20 minutes).
4. Download the `aseprite-linux-x86_64` artifact from the run page.

## Use the artifact

```bash
tar xzf aseprite-1.3.18.6-linux-x86_64.tar.gz
./aseprite-1.3.18.6-linux-x86_64/aseprite
```

Aseprite needs its `data/` directory next to the binary — keep the extracted
folder intact.

Fedora Workstation already ships the runtime libraries (X11/XWayland, GL,
fontconfig, freetype, harfbuzz). If anything is missing:

```bash
sudo dnf install libX11 libXcursor libXi libXrandr mesa-libGL fontconfig
```

## Ibis Paint X workspace

This repo ships an Ibis Paint X-inspired theme and a saved workspace layout in
`ibis-paint-x/`.

Install both into your Aseprite config:

```bash
python3 ibis-paint-x/install.py
```

That adds:

- theme **Ibis Paint X** — light UI, blue accents, slightly larger controls
- workspace layout **Ibis Paint X** — toolbar left, color panel right,
  timeline bottom, matching the general mobile layout

Switch between the Ibis and default setups:

- **Layout:** press `Shift+W` (or click the layout button at the top-right) →
  choose `Ibis Paint X` or `Default`
- **Theme:** `Edit → Preferences → Theme` → choose `Ibis Paint X` or `Default`

To activate both immediately:

```bash
python3 ibis-paint-x/install.py --activate
```

To go back to the default theme + layout:

```bash
python3 ibis-paint-x/install.py --reset
```

**Limitations:** Aseprite's workspace layouts only re-dock existing panels. The
mobile touch UI cannot be reproduced 1:1, and theme and layout are separate
settings (Aseprite has no combined "mode" switch). The theme reuses the official
Aseprite theme sheet (CC-BY-4.0) with a recolored palette and does not change
Aseprite's tool behavior.

New build artifacts also include the theme at
`data/extensions/ibis-paint-x`, so it appears in Preferences even without
running the installer.

## Notes

- Source is built from the official `aseprite/aseprite` repository at the
  selected tag (default `v1.3.18.6`).
- Skia comes from the official prebuilt package referenced by Aseprite's own
  build scripts (`laf/misc/skia-url.sh`).
- Aseprite's EULA permits compiling the source for personal use. Do not
  redistribute the artifact.
