# 게시판 웹 애플리케이션

간단한 게시판 기능을 가진 웹 애플리케이션입니다.

## 구성

- **프론트엔드**: HTML/CSS/JavaScript (단일 페이지)
- **백엔드**: Python Flask
- **데이터베이스**: SQLite

## 기능

- ✅ 게시글 목록 조회
- ✅ 게시글 작성
- ✅ 게시글 상세보기
- ✅ 게시글 수정
- ✅ 게시글 삭제
- ✅ 검색 기능
- ✅ 조회수 기능

## 설치 및 실행

### 1. 필요한 패키지 설치

```bash
cd board-app
pip install -r requirements.txt
```

또는 가상환경 사용:

```bash
cd board-app
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 서버 실행

```bash
python app.py
```

또는 가상환경 사용:

```bash
source venv/bin/activate  # Windows: venv\Scripts\activate
python app.py
```

### 3. 브라우저에서 접속

```
http://localhost:5000
```

## API 엔드포인트

### 게시글 목록 조회
```
GET /api/posts
GET /api/posts?search=검색어
GET /api/posts?page=1&per_page=10
```

### 게시글 상세 조회
```
GET /api/posts/{id}
```

### 게시글 작성
```
POST /api/posts
Content-Type: application/json

{
  "title": "제목",
  "content": "내용",
  "author": "작성자 (선택사항)"
}
```

### 게시글 수정
```
PUT /api/posts/{id}
Content-Type: application/json

{
  "title": "수정된 제목",
  "content": "수정된 내용"
}
```

### 게시글 삭제
```
DELETE /api/posts/{id}
```

## 데이터베이스

SQLite 데이터베이스 파일 (`board.db`)이 자동으로 생성됩니다.

### 테이블 구조

```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    author TEXT DEFAULT '익명',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    views INTEGER DEFAULT 0
);
```

## 파일 구조

```
board-app/
├── app.py              # Flask 서버 (백엔드)
├── requirements.txt    # Python 패키지 목록
├── board.db           # SQLite 데이터베이스 (자동 생성)
├── templates/
│   └── index.html     # 프론트엔드 (단일 페이지)
└── README.md          # 이 파일
```

## 개발 모드

서버는 기본적으로 디버그 모드로 실행됩니다:
- 코드 변경 시 자동 재시작
- 에러 상세 정보 표시

프로덕션 환경에서는 `debug=False`로 변경하세요.

## 문제 해결

### 포트가 이미 사용 중인 경우
```python
# app.py 마지막 줄 수정
app.run(debug=True, host='0.0.0.0', port=5001)  # 다른 포트 사용
```

### 데이터베이스 초기화
```bash
rm board.db  # 데이터베이스 파일 삭제 후 서버 재시작
```
