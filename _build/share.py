"""Render img/share.png (1200x630), the picture shown when the site is linked. Run: python3 _build/share.py ."""
import os, subprocess, sys
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
BRAVE = '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser'
cards = ''.join(f'<div style="background:{c};transform:rotate({r}deg)"><img src="img/{n}.svg"></div>' for n, r, c in
                [('twin', -8, '#a5bcd6'), ('pharmacy', -3, '#4d0e12'), ('shelter', 4, '#e3a597'), ('agentic', 9, '#4f6e96')])
page = os.path.join(ROOT, '_share.html')
open(page, 'w').write(f'''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Yeseva+One&display=swap">
<style>body{{margin:0;width:1200px;height:630px;background:#f7ecea;color:#4d0e12;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:64px;overflow:hidden}}
h1{{font:400 132px/1 "Yeseva One",serif;margin:0}}.d{{display:flex}}.d div{{width:284px;height:213px;border-radius:26px;margin:0 -12px;display:flex;align-items:center;overflow:hidden}}img{{width:100%;height:100%;display:block}}</style>
<h1>Ninar Alsaed</h1><div class="d">{cards}</div>''')
subprocess.run([BRAVE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1200,630', '--force-device-scale-factor=1',
                '--virtual-time-budget=8000', '--screenshot=' + os.path.join(ROOT, 'img/share.png'), 'file://' + page], check=True, capture_output=True, timeout=60)
os.remove(page)
