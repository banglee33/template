"""새 작품 준비하기 (템플릿으로 새 레포를 만들면 한 번 자동으로 실행돼요)

- 파일 안의 {{REPO}}, {{DOMAIN}}, {{OWNER}}, {{TODAY}}, {{VDATE}} 를 실제 값으로 바꿔요.
- CNAME 파일을 만들어요: <레포이름>.ahza.app
- 템플릿 설명(<!--TEMPLATE--> ... <!--/TEMPLATE-->)을 README에서 지워요.
- 다 하면 .github/setup-todo 를 지워서 다시 실행되지 않게 해요.
"""
import datetime as dt
import os
import pathlib
import re

BASE_DOMAIN = "ahza.app"
ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["summary.md", "README.md", "CLAUDE.md", "index.html", "dev/index.html", "manifest.webmanifest", "sw.js"]

owner, repo = os.environ["GITHUB_REPOSITORY"].split("/", 1)
slug = re.sub(r"[^a-z0-9-]+", "-", repo.lower()).strip("-")
domain = f"{slug}.{BASE_DOMAIN}"
today = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date()  # 한국 날짜

values = {
    "{{REPO}}": repo,
    "{{SLUG}}": slug,
    "{{DOMAIN}}": domain,
    "{{OWNER}}": owner,
    "{{TODAY}}": today.isoformat(),
    "{{VDATE}}": today.strftime("%y%m%d"),
}

for name in FILES:
    p = ROOT / name
    if not p.exists():
        continue
    t = p.read_text(encoding="utf-8")
    for k, v in values.items():
        t = t.replace(k, v)
    if name == "README.md":
        t = re.sub(r"<!--TEMPLATE-->.*?<!--/TEMPLATE-->\n*", "", t, flags=re.S)
    p.write_text(t, encoding="utf-8")
    print("바꿈:", name)

(ROOT / "CNAME").write_text(domain + "\n", encoding="utf-8")
print("CNAME:", domain)
(ROOT / ".github/setup-todo").unlink(missing_ok=True)
