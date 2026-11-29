"""썸네일 만들기: 화면을 1200 × 630으로 찍어서 thumbnail.png로 저장해요

사용법 (레포 맨 위 폴더에서):
    python3 tools/make_thumbnail.py                       # index.html 첫 화면
    python3 tools/make_thumbnail.py dev/index.html 3000   # 다른 파일, 3초 기다린 뒤 찍기

더 멋진 썸네일(게임 장면 + 제목)을 원하면 Claude에게 "썸네일 만들어줘"라고 해요.
Playwright와 크롬이 필요해요: pip install playwright && playwright install chromium
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
page = sys.argv[1] if len(sys.argv) > 1 else "index.html"
wait = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
url = page if page.startswith("http") else (ROOT / page).resolve().as_uri()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(url)
    pg.wait_for_timeout(wait)
    pg.screenshot(path=str(ROOT / "thumbnail.png"))
    b.close()
print("thumbnail.png (1200 × 630)")
