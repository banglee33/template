"""정식 버전 만들기: dev/index.html → index.html

사용법 (레포 맨 위 폴더에서):
    python3 tools/build_release.py 261201.01

하는 일
- dev/index.html에서 개발용 부분을 빼요.
    HTML: <!--DEV--> ... <!--/DEV-->
    CSS·JS: /*DEV*/ ... /*/DEV*/
- 화면에 보이는 버전(const VERSION='...';)을 '개발용' 없이 새 번호로 바꿔요.
- summary.md의 제목·설명으로 설명·공유용 meta 태그를 <!--META--><!--/META--> 자리에 넣어요.
- sw.js, summary.md, README.md, plan.html의 버전 번호와 날짜도 같이 바꿔요.
"""
import datetime
import pathlib
import re
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
V = sys.argv[1] if len(sys.argv) > 1 else ""
if not re.fullmatch(r"\d{6}\.\d{2}", V):
    sys.exit("버전은 날짜 6자리.순번 2자리로 써요. 예: 261201.01")
day = datetime.date(2000 + int(V[:2]), int(V[2:4]), int(V[4:6]))


def front(path):
    """summary.md 맨 위 칸(front matter)에서 '이름: 값' 줄만 간단히 읽어요."""
    t = (ROOT / path).read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        k, sep, v = line.partition(":")
        if sep and not line.startswith((" ", "-")):
            out[k.strip()] = v.split(" #")[0].strip().strip('"')
    return out


meta = front("summary.md")
title = meta.get("title", "")
desc = meta.get("description", "")
author = meta.get("author", "뚜민")

s = (ROOT / "dev/index.html").read_text(encoding="utf-8")
s = re.sub(r"[ \t]*<!--DEV-->.*?<!--/DEV-->\n?", "", s, flags=re.S)
s = re.sub(r"/\*DEV\*/.*?/\*/DEV\*/\n?", "", s, flags=re.S)
s, n = re.subn(r"const VERSION='[^']*';", f"const VERSION='{V}';", s)
if n != 1:
    sys.exit("const VERSION='...'; 줄을 dev/index.html에서 하나만 찾을 수 있어야 해요")

tags = f"""<meta name="description" content="{escape(desc)}. 만든이 {escape(author)}">
<meta name="author" content="{escape(author)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)} · 만든이 {escape(author)}">
<meta property="og:image" content="thumbnail.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">"""
s, n = re.subn(r"<!--META-->.*?<!--/META-->", lambda m: tags, s, flags=re.S)
if n != 1:
    print("  (<!--META--><!--/META--> 자리가 없어서 meta 태그를 넣지 않았어요)")

left = [w for w in ("<!--DEV", "/*DEV*/", "개발용") if w in s]
if left:
    sys.exit(f"개발용 부분이 남아 있어요: {left}")
(ROOT / "index.html").write_text(s, encoding="utf-8")


def sub(path, pat, new):
    p = ROOT / path
    if not p.exists():
        return
    t = p.read_text(encoding="utf-8")
    t2, n = re.subn(pat, new, t)
    if n == 0:
        print(f"  (바꿀 곳 없음: {path})")
    p.write_text(t2, encoding="utf-8")


sub("sw.js", r"const VER='[^']*';", f"const VER='{V}';")
sub("summary.md", r'version: "[^"]*"', f'version: "{V}"')
sub("summary.md", r"updated: \S+", f"updated: {day.isoformat()}")
sub("README.md", r"\| 뚜민 \| \d{6}\.\d{2} \|", f"| 뚜민 | {V} |")
sub("plan.html", r"\d{6}\.\d{2}(?=</b>|\)| \(정식| ·|</footer>)", V)
sub("plan.html", r"작성일 <b>[^<]*</b>", f"작성일 <b>{day.year}년 {day.month}월 {day.day}일</b>")
print("정식 버전", V, "완성: index.html")
