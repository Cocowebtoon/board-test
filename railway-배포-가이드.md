# Railway 배포 가이드

## 🚀 Railway로 게시판 배포하기

### Step 1: GitHub 저장소 준비

1. **GitHub에 저장소 생성**
   - https://github.com 접속
   - "New repository" 클릭
   - 저장소 이름: `board-app` (또는 원하는 이름)
   - Public 또는 Private 선택
   - "Create repository" 클릭

2. **로컬에서 Git 초기화 및 푸시**
   ```bash
   cd /Users/user/Marco/slack-bot/board-app
   git init
   git add .
   git commit -m "Initial commit: 게시판 앱"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/board-app.git
   git push -u origin main
   ```

### Step 2: Railway 계정 생성 및 프로젝트 생성

1. **Railway 계정 생성**
   - https://railway.app 접속
   - "Login" 클릭
   - "Login with GitHub" 선택
   - GitHub 계정으로 로그인

2. **새 프로젝트 생성**
   - "New Project" 클릭
   - "Deploy from GitHub repo" 선택
   - 방금 만든 `board-app` 저장소 선택
   - "Deploy Now" 클릭

### Step 3: Railway 설정

1. **서비스 설정 확인**
   - Railway 대시보드에서 프로젝트 열기
   - 자동으로 빌드 및 배포 시작됨

2. **환경 변수 설정 (필요시)**
   - Settings > Variables 탭
   - 현재는 환경 변수 불필요 (SQLite 사용)

3. **도메인 설정**
   - Settings > Networking 탭
   - "Generate Domain" 클릭
   - Railway가 제공하는 도메인 (예: `board-app-production.up.railway.app`)

### Step 4: 배포 확인

1. **배포 로그 확인**
   - Deployments 탭에서 빌드/배포 상태 확인
   - "View Logs"로 상세 로그 확인

2. **접속 테스트**
   - Railway가 제공한 도메인으로 접속
   - 예: `https://board-app-production.up.railway.app`

## 📝 주의사항

### SQLite 데이터베이스
- Railway는 **임시 파일 시스템**을 사용합니다
- 서버 재시작 시 데이터가 사라질 수 있습니다
- 영구 저장이 필요하면 PostgreSQL 사용 권장

### PostgreSQL 사용 (선택사항)

Railway에서 PostgreSQL 추가:
1. Railway 프로젝트에서 "New" > "Database" > "Add PostgreSQL"
2. `app.py` 수정하여 PostgreSQL 연결
3. 환경 변수에서 `DATABASE_URL` 사용

## 🔧 문제 해결

### 배포 실패 시
- 로그 확인: Deployments > View Logs
- `requirements.txt` 확인
- `Procfile` 확인

### 포트 에러
- Railway는 자동으로 PORT 환경 변수 설정
- 코드에서 `os.environ.get('PORT', 5001)` 사용 중

### 데이터베이스 에러
- SQLite 파일 권한 문제 가능
- PostgreSQL 사용 권장

## 💰 비용

Railway 무료 티어:
- $5 크레딧/월 (충분함)
- 500시간 실행 시간
- 테스트용으로 충분

## ✅ 완료!

배포가 완료되면 Railway가 제공하는 URL로 접속할 수 있습니다!
