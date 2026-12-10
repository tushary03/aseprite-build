#!/usr/bin/env python3
"""Install the Ibis Paint X theme + workspace layout into Aseprite.

Usage:
  python3 install.py             # install theme + layout (does not change active settings)
  python3 install.py --activate  # also switch Aseprite to the Ibis theme/layout
  python3 install.py --reset     # switch Aseprite back to the default theme/layout
"""

import argparse
import os
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = Path(os.environ.get("ASEPRITE_CONFIG", Path.home() / ".config" / "aseprite"))
EXTENSIONS = CONFIG / "extensions"
LAYOUTS = CONFIG / "user.aseprite-layouts"
INI = CONFIG / "aseprite.ini"
THEME_ID = "ibis-paint-x"
LAYOUT_ID = "ibis_paint_x"


def install_theme():
    dest = EXTENSIONS / THEME_ID
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(HERE / "extension", dest)
    print(f"theme installed: {dest}")


def install_layout():
    if LAYOUTS.exists():
        tree = ET.parse(LAYOUTS)
        root = tree.getroot()
    else:
        root = ET.Element("layouts")
        tree = ET.ElementTree(root)

    for el in root.findall("layout"):
        if el.get("id") == LAYOUT_ID:
            root.remove(el)

    root.append(ET.parse(HERE / "layout.xml").getroot())
    ET.indent(tree, space="    ")
    tree.write(LAYOUTS, encoding="utf-8", xml_declaration=True)
    print(f"layout installed: {LAYOUTS} ({LAYOUT_ID} = 'Ibis Paint X')")


def set_ini(section, key, value):
    lines = INI.read_text().splitlines() if INI.exists() else []
    sec = f"[{section}]"
    out, in_sec, done = [], False, False
    for line in lines:
        if line.strip().startswith("[") and line.strip().endswith("]"):
            if in_sec and not done:
                out.append(f"{key} = {value}")
                done = True
            in_sec = line.strip() == sec
        if in_sec and line.split("=", 1)[0].strip() == key:
            out.append(f"{key} = {value}")
            done = True
        else:
            out.append(line)
    if not done:
        if not any(l.strip() == sec for l in out):
            out.append(sec)
        out.append(f"{key} = {value}")
    INI.write_text("\n".join(out) + "\n")


def activate():
    set_ini("general", "workspace_layout", LAYOUT_ID)
    set_ini("theme", "selected", THEME_ID)
    print("activated: theme=ibis-paint-x, layout=Ibis Paint X")


def reset():
    set_ini("general", "workspace_layout", "_default_")
    set_ini("theme", "selected", "default")
    print("reset: default theme + workspace layout")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--activate", action="store_true")
    ap.add_argument("--reset", action="store_true")
    args = ap.parse_args()

    if not (CONFIG / "aseprite.ini").exists():
        print(f"warning: {INI} not found (run Aseprite once first)")

    install_theme()
    install_layout()
    if args.activate:
        activate()
    if args.reset:
        reset()


if __name__ == "__main__":
    main()
