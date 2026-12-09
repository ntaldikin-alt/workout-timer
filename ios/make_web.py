#!/usr/bin/env python3
"""Copy the web app into the iOS bundle and make it fully offline (local fonts)."""
import pathlib, re, shutil
root = pathlib.Path(__file__).resolve().parent.parent
web = root / 'ios' / 'EnergyTimer' / 'web'
web.mkdir(parents=True, exist_ok=True)
s = (root / 'index.html').read_text()
s = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', s)
s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n?', '', s)
s = re.sub(r'<link rel="manifest"[^>]*>\n?', '', s)
faces = """<style>
@font-face{font-family:'Barlow Condensed';font-style:italic;font-weight:800;src:url(fonts/BarlowCondensed-ExtraBoldItalic.ttf)}
@font-face{font-family:'Barlow Condensed';font-style:normal;font-weight:800;src:url(fonts/BarlowCondensed-ExtraBold.ttf)}
@font-face{font-family:'Barlow Condensed';font-style:normal;font-weight:700;src:url(fonts/BarlowCondensed-Bold.ttf)}
@font-face{font-family:Inter;font-style:normal;font-weight:100 900;src:url(fonts/Inter.ttf)}
</style>
"""
s = s.replace('<style>', faces + '<style>', 1)
(web / 'index.html').write_text(s)
shutil.copy(root / 'logo-energy.png', web / 'logo-energy.png')
print('web bundle ready:', web)
