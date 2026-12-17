#!/usr/bin/env python3
"""상담기록 앱 조립: template.html + 라이브러리 → 한 개의 HTML.
사용: cd counseling/build && npm install && python3 assemble.py ../상담기록앱_v1.3.0_2026-12-17.html
앱을 고칠 때는 template.html을 고친 뒤 이 스크립트를 실행한다(버전은 template.html 안의 APP_VERSION·화면 표기 3곳을 함께 올린다)."""
import re, sys, base64, subprocess, pathlib

HERE = pathlib.Path(__file__).resolve().parent
NM = HERE / 'node_modules'
OUT = pathlib.Path(sys.argv[1])
h = (HERE / 'template.html').read_text(encoding='utf-8')
assert h.count('%%HEAD%%') == 1

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

# Font Awesome: 쓰는 글꼴(solid, regular)만 내장
fa = (NM / '@fortawesome/fontawesome-free/css/all.min.css').read_text(encoding='utf-8')
def fa_font(m):
    name = m.group(1)
    if name in ('fa-solid-900', 'fa-regular-400'):
        return 'url(data:font/woff2;base64,' + b64(NM / f'@fortawesome/fontawesome-free/webfonts/{name}.woff2') + ')'
    return 'url()'
fa = re.sub(r'url\(\.\./webfonts/([\w-]+)\.woff2\)', fa_font, fa)
fa = re.sub(r',url\(\.\./webfonts/[\w-]+\.ttf\) format\("truetype"\)', '', fa)
fa = re.sub(r' format\("truetype"\)', '', fa)
fa = re.sub(r'@font-face\{[^}]*url\(\)[^}]*\}', '', fa)
fa = re.sub(r'@font-face\{font-family:"(?:FontAwesome|Font Awesome 5 [A-Za-z]+)"[^}]*\}', '', fa)
assert 'webfonts/' not in fa

# Tailwind 컴파일(런타임 CDN 없이)
subprocess.run([str(NM / '.bin/tailwindcss'), '-i', 'tw-in.css', '-c', 'tw.config.js', '-o', '/tmp/tw-out.css', '--minify'],
               check=True, cwd=HERE, capture_output=True)
tw = pathlib.Path('/tmp/tw-out.css').read_text(encoding='utf-8')

def lib(p):
    t = (NM / p).read_text(encoding='utf-8')
    t = re.sub(r'//# sourceMappingURL=\S+', '', t)
    assert '</script' not in t.lower()
    return t
chart, xlsx = lib('chart.js/dist/chart.umd.js'), lib('xlsx/dist/xlsx.full.min.js')

csp = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
       "font-src data:; img-src data: blob:; "
       "connect-src https://script.google.com https://script.googleusercontent.com; "
       "base-uri 'none'; form-action 'none'; frame-src 'none'; object-src 'none'")
head = (f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
        '<!-- 외부 라이브러리는 모두 이 파일 안에 내장되어 있습니다(Tailwind CSS 3.4.16 컴파일본, Font Awesome Free 6.5.1, Chart.js 4.4.1, SheetJS 0.18.5). 인터넷 없이도 열립니다. -->\n'
        f'<style>{tw}</style>\n<style>{fa}</style>\n<script>{chart}</script>\n<script>{xlsx}</script>')
OUT.write_text(h.replace('%%HEAD%%', head), encoding='utf-8')
print('written', OUT, OUT.stat().st_size // 1024, 'KB')
