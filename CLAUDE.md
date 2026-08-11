# board-test

간단한 게시판 웹 애플리케이션. Flask + SQLite + 단일 페이지 프론트엔드.

## 구조

| 경로 | 역할 |
|---|---|
| `app.py` | Flask 서버. API 전부 여기 (217줄, 단일 파일) |
| `templates/index.html` | 프론트엔드 전체 (단일 페이지) |
| `board.db` | SQLite. 자동 생성, gitignore 처리됨 |
| `requirements.txt` / `runtime.txt` / `Procfile` / `railway.json` | Railway 배포 설정 |

API: `GET/POST /api/posts`, `GET/PUT/DELETE /api/posts/<id>` — 상세는 `README.md` 참고.

## 실행

```bash
pip install -r requirements.txt
python app.py     # http://localhost:5001
```

포트는 `PORT` 환경변수로 오버라이드 (Railway용). 기본 5001, `debug=False`.

## 규칙

- 브랜치: `claude/claude-cowork-code-diff-6c4q1g` 에서 작업. `main` 에 직접 푸시 금지.
- 시간은 KST(UTC+9) 기준. `datetime.now(timezone(timedelta(hours=9)))` 패턴 유지.
- `board.db` 는 절대 커밋하지 않는다.

## 세션 맥락 이어가기 (중요)

이 저장소는 **세션 간·기기 간 맥락을 `.context/` 에 저장**한다. 세션은 사라져도 깃은 남으므로,
여기 적힌 것만이 다음 세션으로 넘어간다.

**작업 시작할 때** — `.context/open-questions.md` 를 먼저 읽는다. 그 다음
`.context/log/` 의 최신 파일 1~2개, 설계 판단이 걸린 작업이면 `.context/decisions.md`.

**작업 끝낼 때 (매번)** — 컨텍스트를 갱신하고 커밋·푸시한다. 컨테이너는 예고 없이
회수되므로 "나중에"는 없다.

1. `.context/log/<오늘 날짜>.md` 에 이번 세션에서 한 일 / 왜 그렇게 했는지 / 막힌 것 추가
2. 방향을 바꾼 판단이 있었으면 `.context/decisions.md` 에 한 줄
3. 다음에 이어서 할 일이 남았으면 `.context/open-questions.md` 갱신
4. 커밋 후 `git push -u origin claude/claude-cowork-code-diff-6c4q1g`

작성 원칙은 `.context/README.md` 참고.
