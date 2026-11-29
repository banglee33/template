<!--TEMPLATE-->
# 뚜민 작품 템플릿

새 게임이나 서비스를 만들 때 이 레포에서 시작해요. 허브(https://banglee.ahza.app)에 올라가는 데 필요한 것이 다 들어 있어요.
**이 칸은 새 레포를 만들면 자동으로 지워져요.**

## 새 작품 만드는 순서

1. 이 레포 위쪽의 **Use this template → Create a new repository**를 눌러요.
   - 레포 이름은 **영어 소문자와 -**로 지어요 (예: `space-cat`). 이 이름이 주소가 돼요: `space-cat.ahza.app`
   - **Public**으로 만들어요.
2. 1분쯤 기다려요. **Actions** 탭의 "새 작품 준비하기"가 초록색이 되면, CNAME, summary.md, README.md에 레포 이름이 채워져 있어요.
3. DNS에 서브도메인을 추가해요: `레포이름` CNAME → `banglee33.github.io`
4. **Settings → Pages**에서 Source는 **Deploy from a branch**, Branch는 **main / (root)**를 골라 저장해요. Custom domain에 주소가 보이고 인증서가 준비되면 **Enforce HTTPS**를 켜요.
5. (선택) **Settings → Secrets and variables → Actions → New repository secret**에서 이름 `HUB_TOKEN`으로 허브 알림 토큰을 저장해요. 그러면 작품을 올릴 때마다 1~2분 안에 허브가 바뀌어요.
   - 토큰 만들기: 깃헙 **Settings → Developer settings → Fine-grained tokens → Generate new token**
   - Repository access는 **Only select repositories → ttumin-hub**, Permissions는 **Contents: Read and write**
   - 토큰 하나를 여러 작품 레포에 같이 저장해도 돼요. 만료되면 새로 만들어서 다시 저장해요.
   - 저장하지 않아도 허브는 1시간 안에 알아서 바뀌어요.
6. Claude 새 채팅에서 레포 주소를 알려 주고 **"CLAUDE.md 읽고 새 작품 만들어줘"**라고 해요.
7. 허브에 보여줄 준비가 되면 레포 **About(톱니바퀴) → Topics**에 `ttumin-hub`를 달아요.

## 이 템플릿 레포 자체 설정 (처음 한 번)

- **Settings → General → Template repository**에 체크해요. (허브는 템플릿 레포를 목록에 넣지 않아요)
- 이 레포에서는 "새 작품 준비하기"와 "허브에 알리기"가 실행되지 않아요.
<!--/TEMPLATE-->
# {{REPO}}

![{{REPO}} 썸네일](thumbnail.png)

어떤 작품인지 한두 문장으로 소개해요.
휴대폰과 컴퓨터 브라우저에서 설치 없이 바로 할 수 있어요.

**▶ 하러 가기: https://{{DOMAIN}}**

| 만든이 | 버전 | 장르 |
|---|---|---|
| 뚜민 | {{VDATE}}.00 | (장르) |

## 어떤 작품인가요?

- (규칙과 목표)

## 조작법

| 하고 싶은 것 | 휴대폰 | 컴퓨터 |
|---|---|---|
| (예: 움직이기) | (조이스틱) | (방향키) |

## 앱으로 설치하기

- **안드로이드 · 컴퓨터 크롬:** 주소창의 설치 버튼이나 메뉴의 **앱 설치**를 눌러요.
- **아이폰 · 아이패드:** 사파리 아래쪽 공유 버튼 → **홈 화면에 추가**를 눌러요.

## 이어서 개발하기

1. `dev/index.html`을 고쳐요.
2. 다 되면 정식 버전을 만들어요: `python3 tools/build_release.py 261201.01`
3. 바뀐 파일을 깃헙에 올려요.

Claude와 새 채팅에서 이어서 만들 때는 이 레포 주소를 알려 주고 "CLAUDE.md 읽고 이어서 개발해줘"라고 하면 돼요.

## 버전

버전은 `날짜 6자리.그날 올린 순번`으로 붙여요. 예: `261201.03`은 2026년 12월 1일에 올린 세 번째 버전이에요.

---

만든이 **뚜민**
