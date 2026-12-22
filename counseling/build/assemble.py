#!/usr/bin/env python3
"""상담기록 앱 조립: template.html + 라이브러리 → 한 개의 HTML.
사용: cd counseling/build && npm install && python3 assemble.py ../상담기록앱_v1.4.0_2026-12-22.html
앱을 고칠 때는 template.html을 고친 뒤 이 스크립트를 실행한다(버전은 template.html 맨 앞 설정 블록 한 곳만 올린다)."""
import re, sys, base64, subprocess, pathlib

HERE = pathlib.Path(__file__).resolve().parent
NM = HERE / 'node_modules'
OUT = pathlib.Path(sys.argv[1])
h = (HERE / 'template.html').read_text(encoding='utf-8')
assert h.count('%%HEAD%%') == 1

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

# Pretendard: 공식 배포본의 한글 기본 글자 판(보통·굵게)을 고치지 않고 그대로 내장. 없는 글자는 PC의 글꼴로 보인다.
PT = NM / 'pretendard/dist/web/static/woff2-subset'
font = ''.join(
    f"@font-face{{font-family:'Pretendard';font-weight:{w};font-display:block;"
    f"src:url(data:font/woff2;base64,{b64(PT / f'Pretendard-{n}.subset.woff2')}) format('woff2')}}"
    for w, n in ((400, 'Regular'), (700, 'Bold')))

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
        '<!-- 외부 라이브러리는 모두 이 파일 안에 내장되어 있습니다(Tailwind CSS 3.4.16 컴파일본, Pretendard 1.3.9, Chart.js 4.4.1, SheetJS 0.18.5). 인터넷 없이도 열립니다.\n'
        '     Pretendard: Copyright (c) 2021, Kil Hyung-jin, with Reserved Font Name Pretendard. SIL Open Font License 1.1 (https://openfontlicense.org) -->\n'
        f'<style>{tw}</style>\n<style>{font}</style>\n<script>{chart}</script>\n<script>{xlsx}</script>')
OUT.write_text(h.replace('%%HEAD%%', head), encoding='utf-8')
print('written', OUT, OUT.stat().st_size // 1024, 'KB')
