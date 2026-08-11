#!/usr/bin/env bash
# SessionStart 훅: .context/ 의 미결 항목과 최신 세션 로그를 세션 컨텍스트에 주입한다.
# 새 세션은 저장소를 새로 클론해서 시작하므로, 여기서 읽어주지 않으면 이전 맥락은 없는 것과 같다.
#
# 실패해도 세션을 막지 않는다 — 항상 exit 0.

set -u

ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
CTX="$ROOT/.context"

[ -d "$CTX" ] || exit 0

echo "=== .context/ — 이전 세션에서 이어지는 맥락 ==="
echo "(전체 규칙은 CLAUDE.md, 작성 원칙은 .context/README.md)"

if [ -f "$CTX/open-questions.md" ]; then
  echo
  echo "----- open-questions.md -----"
  cat "$CTX/open-questions.md"
fi

# 최신 세션 로그 2개까지
if [ -d "$CTX/log" ]; then
  for f in $(ls -1 "$CTX"/log/*.md 2>/dev/null | sort | tail -2); do
    echo
    echo "----- log/$(basename "$f") -----"
    cat "$f"
  done
fi

echo
echo "----- 세션 종료 전 -----"
echo ".context/log/\$(date +%F).md 갱신 → 커밋 → push. 컨테이너는 예고 없이 회수된다."

exit 0
