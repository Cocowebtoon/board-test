#!/bin/bash
# ngrok 설치 및 실행 스크립트

echo "=== ngrok 설정 ==="

# ngrok 설치 확인
if ! command -v ngrok &> /dev/null; then
    echo "ngrok이 설치되어 있지 않습니다."
    echo ""
    echo "설치 방법:"
    echo "1. Homebrew로 설치:"
    echo "   brew install ngrok/ngrok/ngrok"
    echo ""
    echo "2. 또는 공식 사이트에서 다운로드:"
    echo "   https://ngrok.com/download"
    echo ""
    echo "3. ngrok 계정 생성 및 인증:"
    echo "   ngrok config add-authtoken YOUR_TOKEN"
    echo ""
    exit 1
fi

echo "✅ ngrok이 설치되어 있습니다."
echo ""
echo "ngrok을 실행합니다..."
echo "포트 5001을 외부에 노출합니다."
echo ""

# ngrok 실행 (포트 5001)
ngrok http 5001
