# template 개발 메모

이어서 개발하는 사람(그리고 Claude)이 먼저 읽는 파일이에요.

## 누가, 어떻게

- 기획자는 초등학교 3학년 **뚜민**이고, 보호자가 같이 개발해요.
- 설명은 **한국어로, 초등학생이 이해할 수 있게** 쉽게 해요. 어려운 말은 풀어서 써요.
- 게임 화면과 문서에는 만든 사람을 **"만든이 뚜민"** 하나만 표시해요.
- 기획자가 정한 규칙은 아래 "꼭 지킬 규칙"에 적고, 바꾸기 전에 꼭 물어봐요.

## 처음 시작할 때 (이 레포가 아직 "만드는 중" 시작 화면이면)

1. 뚜민에게 어떤 게임(또는 서비스)을 만들고 싶은지 물어봐요. 종이에 그린 기획 그림이 있으면 `docs/`에 넣어요.
2. 기획서 `plan.html`을 만들어요. 화면, 규칙, 조작법, 단계를 쉬운 말로 정리해요.
3. `dev/index.html`에 만들어요. 기획자가 해 보고 고치는 과정을 되풀이해요.
4. 아이콘(`tools/icon.svg`, `tools/icon-mask.svg` → `python3 tools/make_icons.py`)과 썸네일(`thumbnail.png`, 1200 × 630)을 작품에 맞게 바꿔요.
5. `summary.md`를 채워요. 제목, 설명, 장르, 태그, 기획 그림을 넣어요.
6. 정식 버전을 만들어서 올려요.
7. 허브에 보여줄 준비가 되면 레포에 토픽 `ttumin-hub`를 달아요. (보호자가 해요)

## 꼭 지킬 규칙 (기획자가 정한 것)

- (작품마다 여기에 적어요)

## 작업 순서

1. **개발용(`dev/index.html`)을 먼저 고쳐요.** 버전 표시는 `'261201.01 개발용'`처럼 뒤에 "개발용"을 붙여요.
   - 테스트 메뉴처럼 정식 버전에서 뺄 부분은 이렇게 감싸요.
     - HTML: `<!--DEV--> ... <!--/DEV-->`
     - CSS·JS: `/*DEV*/ ... /*/DEV*/`
2. 기획자가 해 보고 "정식 버전 만들어줘"라고 하면 정식 버전을 만들어요:
   `python3 tools/build_release.py <버전>`
   - 개발용 부분을 빼고 `index.html`을 만들어요. `summary.md`로 공유용 meta 태그도 넣어요.
   - `sw.js`, `summary.md`, `README.md`, `plan.html`의 버전과 날짜도 같이 바꿔요.
3. **게임이 바뀌면 기획서(`plan.html`)와 `summary.md`도 같이 고쳐요.**
4. 바뀐 파일을 깃헙에 올려요. 깃헙 페이지(main, 맨 위 폴더)로 `https://template.ahza.app`에 배포돼요.
   - `summary.md`, 아이콘, 썸네일, `docs/`가 바뀌면 허브(https://banglee.ahza.app)에 알아서 알려요.

## 버전 붙이는 법

정식 버전 기준으로 `날짜 6자리.그날 순번 2자리`를 써요. 예: `261201.03`은 2026년 12월 1일 세 번째 정식 버전이에요. 다음 날 첫 버전은 `.01`부터 다시 시작해요.

## 허브 약속 (허브가 이 파일들을 읽어요)

| 파일 | 약속 |
|---|---|
| `summary.md` | 맨 위 칸: `title, version, author, created, updated, description, type(게임/서비스), status(만드는 중/완성), url, repo, thumbnail, icon, play, plan, sketches, genre, platforms, orientation, language, tags` |
| `icon-512.png` | 512 × 512 앱 아이콘 |
| `thumbnail.png` | 1200 × 630. 작품 목록 카드와 카톡 공유 미리보기에 써요 |
| `docs/` | 기획 그림 사진. `summary.md`의 `sketches`에 적어요 |

- `summary.md` 본문(`# 제목` 아래)은 허브 작품 페이지의 "어떤 작품인가요?"에 나와요.
- 완성되면 `status: 완성`으로 바꿔요.

## 안전 규칙

- 실명, 학교, 사는 곳, 얼굴 사진은 화면과 파일 어디에도 넣지 않아요.
- 개인 정보를 모으거나 서버로 보내지 않아요. 이름과 기록은 이 기기의 `localStorage`에만 저장해요.
- `localStorage` 키와 캐시 이름은 `template-`로 시작해요. (다른 작품과 섞이지 않게)
- 광고, 결제, 추적 코드는 넣지 않아요.

## 기술 기본

- HTML 파일 하나에 그림(Canvas·SVG·CSS), 소리(Web Audio), 코드를 모두 넣는 걸 기본으로 해요.
- 휴대폰이 먼저예요. 터치와 키보드를 모두 지원하고, 가로·세로 화면에서 다 돼요.
- 앱으로 설치(PWA): `manifest.webmanifest`, `sw.js`. 새 파일을 추가하면 `sw.js`의 `FILES`에도 넣어요.
- 약한 휴대폰에서도 부드럽게 돌아가게 해요. 미리 그려 두기, 화면 밖은 그리지 않기 등을 써요.

## 파일

| 파일 | 내용 |
|---|---|
| `dev/index.html` | **원본.** 개발용 (테스트 메뉴 포함) |
| `index.html` | 정식 버전. 직접 고치지 말고 `build_release.py`로 만들어요 |
| `plan.html` | 기획서 |
| `summary.md` | 허브와 다른 사이트 목록용 요약 |
| `manifest.webmanifest`, `sw.js` | 앱 설치, 오프라인 |
| `icon-*.png` | 앱 아이콘. 원본은 `tools/icon.svg`, `tools/icon-mask.svg` |
| `thumbnail.png` | 1200 × 630 썸네일. `tools/make_thumbnail.py`로 화면을 찍을 수도 있어요 |
| `docs/` | 기획 그림 사진 |
| `CNAME` | 깃헙 페이지 주소 `template.ahza.app` |
| `.github/workflows/notify-hub.yml` | 허브에 알리기 |
