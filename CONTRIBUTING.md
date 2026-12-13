# qaechi.github.io에 글 올리기

이 저장소의 `main`에 머지되면 사이트가 바로 배포됩니다.
그래서 모든 변경은 PR로 올리고, 코드 소유자(`.github/CODEOWNERS`)가 승인해야 머지됩니다.
글쓴이가 직접 머지하지 않습니다. 승인한 사람이 머지합니다.

## 처음 한 번

1. `qaechi` 조직의 `content-writers` 팀에 들어가 있어야 브랜치를 올릴 수 있습니다. 없으면 관리자에게 요청합니다.
2. 저장소를 복제하고 의존성을 설치합니다.

   ```bash
   gh repo clone qaechi/qaechi.github.io
   cd qaechi.github.io
   pip install -r requirements.txt
   ```

3. `docs/blog/.authors.yml`에 내 항목을 추가합니다. 첫 글 PR에 같이 넣으면 됩니다.

   ```yaml
     gildong:                       # front matter authors: [gildong] 에 쓰는 id
       name: Gildong Hong
       description: Backend engineer, qaechi
       avatar: https://github.com/<github-id>.png?size=96
       url: https://github.com/<github-id>
   ```

## 글 하나 올리기

1. 브랜치를 만들고 글 뼈대를 생성합니다.

   ```bash
   git switch -c blog/<slug>
   python tools/new_post.py "LLM extraction with citations: what it means, and why ..." --category LLM --tags llm,pdf --author gildong
   ```

   - 카테고리는 `LLM`, `Parsing`, `Engineering`, `Benchmarks`, `Releases` 중 하나입니다.
   - slug는 주소(`/blog/<slug>/`)가 됩니다. 영어 소문자를 하이픈으로 잇고, 검색어를 담습니다.
   - `--date 2026-12-20`처럼 미래 날짜를 주면 그날 00:05(KST)에 공개됩니다.

2. 한국어판이 있으면 같은 slug로 만듭니다. 파일 이름이 같아야 두 글이 번역 짝으로 연결됩니다.

   ```bash
   python tools/new_post.py "인용 근거 LLM 추출: ..." --ko --slug <영어 글 slug> --category LLM --author gildong
   ```

3. `docs/blog/posts/<날짜>-<slug>.md`의 `TODO`를 채워 본문을 씁니다. 문장과 구성은 [BLOG-STYLE.md](BLOG-STYLE.md)를 따릅니다.

4. 로컬에서 확인합니다.

   ```bash
   python tools/check_posts.py
   mkdocs serve        # http://127.0.0.1:8000/blog/ , 미래 날짜 글도 보입니다
   ```

5. 커밋하고 푸시한 뒤 PR을 엽니다. PR 본문의 점검 목록을 채웁니다.

   ```bash
   git add docs/blog docs/ko/blog docs/assets/blog
   git commit -m "docs(blog): <글 제목 요약>"
   git push -u origin blog/<slug>
   gh pr create --fill
   ```

## 본문에 쓸 수 있는 것

폰트, 색, 줄 간격, 정렬은 사이트 테마가 정합니다. 본문에서 바꾸지 않습니다. 글쓴이는 마크다운만 씁니다.

| 쓰고 싶은 것 | 쓰는 법 |
|---|---|
| 이미지 | `docs/assets/blog/<slug>/`에 파일을 두고 `![그림의 요지 한 문장](../../assets/blog/<slug>/파일.png)` |
| 이미지 폭 고정 | 뒤에 `{ width="800" }`. 스크린샷은 원본 폭을 적어 흐려지지 않게 합니다 |
| 차트 | SVG로 만들어 이미지처럼 넣습니다. 영어판과 한국어판은 `chart.en.svg`, `chart.ko.svg`로 나눕니다 |
| 표 | 마크다운 표. 비교 표와 `상황 → 처방` 표에 씁니다 |
| 도표 | ` ```mermaid ` 코드 블록 |
| 코드 | 언어를 적은 코드 블록. 실제로 돌아가는 최소 예제만 넣습니다 |
| 강조 | `==형광펜==`, `**굵게**`. 글 하나에 한두 번만 씁니다 |
| 접기, 탭, 알림 상자 | `??? note`, `=== "탭"`, `!!! note`. 흐름을 끊으니 되도록 쓰지 않습니다 |

- 이미지 alt는 비워 두지 않습니다. `check_posts.py`가 막습니다. 검색 노출에도 쓰이므로 그림이 말하는 것을 적습니다.
- 위 표에 없는 모양(새 상자, 2단 배치 등)이 필요하면 글에 HTML과 스타일을 직접 넣지 말고 이슈로 요청합니다.
  공통 부품으로 만들어 모든 글이 같은 모양을 쓰게 합니다.

## 링크 미리보기 카드

`new_post.py`가 글마다 카드(`docs/assets/blog/<slug>/og.png`)를 그립니다.
이 스크립트는 Windows 시스템 폰트(맑은 고딕, Segoe UI)를 쓰므로 macOS와 Linux에서는 실패합니다.
그때는 카드 없이 PR을 올리고 본문에 "카드 필요"라고 적습니다. 검토자가 Windows에서 만들어 같은 브랜치에 커밋합니다.
카드가 없는 동안에는 PR의 `Check blog posts` 검사가 실패하고, 카드가 들어가면 통과합니다.
제목을 바꾸면 카드도 다시 그려야 합니다.

## 검토와 공개

- PR마다 Pages 워크플로가 글을 검사하고 사이트를 빌드합니다. 이 단계에서는 배포하지 않습니다.
- 빌드된 사이트는 PR의 Checks → `Pages` 실행 화면 → Artifacts의 `site-preview`로 내려받을 수 있습니다.
  `site-preview` 폴더에 압축을 풀고 다음 명령을 실행한 뒤 `http://localhost:8000/blog/`를 엽니다. 미래 날짜 글은 빌드에서 빠지므로 `mkdocs serve`로 봅니다.

  ```bash
  python -m http.server 8000 -d site-preview
  ```

- 코드 소유자가 승인하고 머지하면 배포됩니다. 승인 뒤에 커밋을 추가하면 승인이 풀리므로 다시 받아야 합니다.
- 공개된 글을 고칠 때도 같은 절차를 밟습니다. 내용이 바뀌었으면 front matter에 `date.updated`를 추가합니다.
