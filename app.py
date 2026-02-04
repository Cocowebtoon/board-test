"""
게시판 웹 애플리케이션 - Flask 서버
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime, timezone, timedelta

app = Flask(__name__)
CORS(app)

# 데이터베이스 파일 경로
DB_FILE = 'board.db'

def init_db():
    """데이터베이스 초기화"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            author TEXT DEFAULT '익명',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            views INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ 데이터베이스 초기화 완료")

def get_db_connection():
    """데이터베이스 연결"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# ==================== API 엔드포인트 ====================

@app.route('/')
def index():
    """메인 페이지 - 게시판 목록"""
    return render_template('index.html')

@app.route('/api/posts', methods=['GET'])
def get_posts():
    """게시글 목록 조회"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 페이지네이션 (선택사항)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    offset = (page - 1) * per_page
    
    # 검색 기능
    search = request.args.get('search', '')
    
    if search:
        cursor.execute('''
            SELECT * FROM posts 
            WHERE title LIKE ? OR content LIKE ?
            ORDER BY created_at DESC
            LIMIT ? OFFSET ?
        ''', (f'%{search}%', f'%{search}%', per_page, offset))
    else:
        cursor.execute('''
            SELECT * FROM posts 
            ORDER BY created_at DESC
            LIMIT ? OFFSET ?
        ''', (per_page, offset))
    
    posts = cursor.fetchall()
    
    # 전체 개수 조회
    if search:
        cursor.execute('''
            SELECT COUNT(*) FROM posts 
            WHERE title LIKE ? OR content LIKE ?
        ''', (f'%{search}%', f'%{search}%'))
    else:
        cursor.execute('SELECT COUNT(*) FROM posts')
    
    total = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'posts': [dict(post) for post in posts],
        'total': total,
        'page': page,
        'per_page': per_page
    })

@app.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    """게시글 상세 조회"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 조회수 증가
    cursor.execute('UPDATE posts SET views = views + 1 WHERE id = ?', (post_id,))
    conn.commit()
    
    cursor.execute('SELECT * FROM posts WHERE id = ?', (post_id,))
    post = cursor.fetchone()
    
    conn.close()
    
    if post:
        return jsonify(dict(post))
    else:
        return jsonify({'error': '게시글을 찾을 수 없습니다.'}), 404

@app.route('/api/posts', methods=['POST'])
def create_post():
    """게시글 작성"""
    data = request.json
    
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    author = data.get('author', '익명').strip() or '익명'
    
    if not title or not content:
        return jsonify({'error': '제목과 내용을 입력해주세요.'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 한국 시간대 (UTC+9)
    kst = timezone(timedelta(hours=9))
    now_kst = datetime.now(kst)
    
    cursor.execute('''
        INSERT INTO posts (title, content, author, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (title, content, author, now_kst, now_kst))
    
    conn.commit()
    post_id = cursor.lastrowid
    conn.close()
    
    return jsonify({'id': post_id, 'message': '게시글이 작성되었습니다.'}), 201

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    """게시글 수정"""
    data = request.json
    
    title = data.get('title', '').strip()
    content = data.get('content', '').strip()
    
    if not title or not content:
        return jsonify({'error': '제목과 내용을 입력해주세요.'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 한국 시간대 (UTC+9)
    kst = timezone(timedelta(hours=9))
    now_kst = datetime.now(kst)
    
    cursor.execute('''
        UPDATE posts 
        SET title = ?, content = ?, updated_at = ?
        WHERE id = ?
    ''', (title, content, now_kst, post_id))
    
    conn.commit()
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': '게시글을 찾을 수 없습니다.'}), 404
    
    conn.close()
    return jsonify({'message': '게시글이 수정되었습니다.'})

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    """게시글 삭제"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM posts WHERE id = ?', (post_id,))
    conn.commit()
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': '게시글을 찾을 수 없습니다.'}), 404
    
    conn.close()
    return jsonify({'message': '게시글이 삭제되었습니다.'})

# ==================== 실행 ====================

if __name__ == '__main__':
    # 데이터베이스 초기화
    init_db()
    
    # 포트 설정 (Railway는 PORT 환경 변수 사용)
    port = int(os.environ.get('PORT', 5001))
    
    # 서버 실행
    print("=" * 60)
    print("게시판 서버 시작")
    print("=" * 60)
    print(f"서버 주소: http://0.0.0.0:{port}")
    print("=" * 60)
    
    # Railway에서는 debug=False 권장
    app.run(debug=False, host='0.0.0.0', port=port)
