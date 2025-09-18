#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真实试卷获取API
提供试卷获取、解析、存储等接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from exam_paper_fetcher import ExamPaperFetcher
from adaptive_question_selector import AdaptiveQuestionSelector
import json

app = Flask(__name__)
CORS(app)

fetcher = ExamPaperFetcher()
selector = AdaptiveQuestionSelector(fetcher.db_path)

@app.route('/api/exam-papers/fetch', methods=['POST'])
def fetch_exam_papers():
    """获取真实试卷"""
    try:
        data = request.get_json()
        subject = data.get('subject')
        grade = data.get('grade', '初二')
        source = data.get('source', '本地模拟')
        limit = data.get('limit', 5)
        
        if not subject:
            return jsonify({'success': False, 'message': '缺少学科参数'}), 400
        
        # 获取试卷
        papers = fetcher.fetch_papers_from_source(source, subject, grade, limit)
        
        # 解析试卷结构
        parsed_papers = [fetcher.parse_paper_structure(paper) for paper in papers]
        
        # 保存到数据库
        if parsed_papers:
            fetcher.save_papers_to_db(parsed_papers, subject, grade)
        
        return jsonify({
            'success': True,
            'papers': parsed_papers,
            'count': len(parsed_papers),
            'message': f'成功获取 {len(parsed_papers)} 份{subject}试卷'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取试卷失败: {str(e)}'}), 500

@app.route('/api/exam-papers/list', methods=['GET'])
def list_exam_papers():
    """获取试卷列表"""
    try:
        subject = request.args.get('subject')
        grade = request.args.get('grade')
        
        # 查询数据库
        import sqlite3
        conn = sqlite3.connect(fetcher.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        query = "SELECT * FROM exam_papers WHERE 1=1"
        params = []
        
        if subject:
            query += " AND subject = ?"
            params.append(subject)
        
        if grade:
            query += " AND grade = ?"
            params.append(grade)
        
        query += " ORDER BY created_at DESC"
        
        cursor.execute(query, params)
        papers = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({
            'success': True,
            'papers': papers,
            'count': len(papers)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取试卷列表失败: {str(e)}'}), 500

@app.route('/api/exam-papers/<paper_id>/questions', methods=['GET'])
def get_paper_questions(paper_id):
    """获取试卷题目"""
    try:
        import sqlite3
        conn = sqlite3.connect(fetcher.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # 获取试卷信息
        cursor.execute('SELECT * FROM exam_papers WHERE paper_id = ?', (paper_id,))
        paper = cursor.fetchone()
        
        if not paper:
            return jsonify({'success': False, 'message': '试卷不存在'}), 404
        
        # 获取题目
        cursor.execute('''
            SELECT q.*, s.step_by_step_solution, s.key_concepts, s.tips
            FROM questions q
            LEFT JOIN solutions s ON q.question_id = s.question_id
            WHERE q.source_paper = ?
            ORDER BY q.question_id
        ''', (paper_id,))
        
        questions = []
        for row in cursor.fetchall():
            question = dict(row)
            if question['options']:
                question['options'] = json.loads(question['options'])
            questions.append(question)
        
        conn.close()
        
        return jsonify({
            'success': True,
            'paper': dict(paper),
            'questions': questions,
            'count': len(questions)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取试卷题目失败: {str(e)}'}), 500

@app.route('/api/exam-papers/sources', methods=['GET'])
def get_paper_sources():
    """获取试卷来源"""
    try:
        sources = [
            {
                "name": "中考网",
                "description": "专业的中考资源网站",
                "coverage": "全国各省市中考真题",
                "update_frequency": "每年更新",
                "enabled": True
            },
            {
                "name": "学科网",
                "description": "综合性教育资源平台",
                "coverage": "全国重点中学试卷",
                "update_frequency": "实时更新",
                "enabled": True
            },
            {
                "name": "菁优网",
                "description": "专业题库网站",
                "coverage": "名校模拟试卷",
                "update_frequency": "每月更新",
                "enabled": True
            },
            {
                "name": "本地模拟",
                "description": "系统内置模拟试卷",
                "coverage": "各学科基础题目",
                "update_frequency": "实时生成",
                "enabled": True
            }
        ]
        
        return jsonify({
            'success': True,
            'sources': sources
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取来源信息失败: {str(e)}'}), 500

@app.route('/api/exam-papers/analyze', methods=['POST'])
def analyze_paper():
    """分析试卷特征"""
    try:
        data = request.get_json()
        paper_id = data.get('paper_id')
        
        if not paper_id:
            return jsonify({'success': False, 'message': '缺少试卷ID'}), 400
        
        # 获取试卷和题目
        import sqlite3
        conn = sqlite3.connect(fetcher.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM exam_papers WHERE paper_id = ?', (paper_id,))
        paper = cursor.fetchone()
        
        if not paper:
            return jsonify({'success': False, 'message': '试卷不存在'}), 404
        
        cursor.execute('''
            SELECT difficulty, knowledge_point, question_type, score
            FROM questions 
            WHERE source_paper = ?
        ''', (paper_id,))
        
        questions = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        # 分析试卷特征
        analysis = {
            "total_questions": len(questions),
            "difficulty_distribution": {},
            "knowledge_point_coverage": {},
            "question_type_distribution": {},
            "total_score": sum(q['score'] for q in questions),
            "average_score_per_question": sum(q['score'] for q in questions) / len(questions) if questions else 0
        }
        
        # 统计难度分布
        for q in questions:
            diff = q['difficulty']
            analysis["difficulty_distribution"][diff] = analysis["difficulty_distribution"].get(diff, 0) + 1
        
        # 统计知识点覆盖
        for q in questions:
            if q['knowledge_point']:
                kps = q['knowledge_point'].split(',')
                for kp in kps:
                    kp = kp.strip()
                    if kp:
                        analysis["knowledge_point_coverage"][kp] = analysis["knowledge_point_coverage"].get(kp, 0) + 1
        
        # 统计题型分布
        for q in questions:
            qtype = q['question_type']
            analysis["question_type_distribution"][qtype] = analysis["question_type_distribution"].get(qtype, 0) + 1
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'paper_info': dict(paper)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'分析试卷失败: {str(e)}'}), 500

@app.route('/api/submit-answer', methods=['POST'])
def submit_answer():
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        question_id = data.get('question_id')
        user_answer = data.get('user_answer')
        subject = data.get('subject')
        knowledge_points = data.get('knowledge_points', '')
        time_spent = int(data.get('time_spent', 0))
        correct_answer = data.get('correct_answer')

        if not all([user_id, question_id, subject]):
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400

        is_correct = 1 if (correct_answer is not None and str(user_answer) == str(correct_answer)) else 0

        import sqlite3
        conn = sqlite3.connect(fetcher.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_answers (
                answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                question_id TEXT,
                user_answer TEXT,
                is_correct INTEGER,
                time_spent INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_progress (
                user_id TEXT,
                subject TEXT,
                knowledge_point TEXT,
                total_attempts INTEGER DEFAULT 0,
                correct_attempts INTEGER DEFAULT 0,
                last_attempt TIMESTAMP,
                PRIMARY KEY (user_id, subject, knowledge_point)
            )
        ''')

        cursor.execute('''
            INSERT INTO user_answers (user_id, question_id, user_answer, is_correct, time_spent)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, question_id, str(user_answer), is_correct, time_spent))

        from datetime import datetime
        now = datetime.now().isoformat()
        for kp in (knowledge_points or '').split(','):
            kp = kp.strip()
            if not kp:
                continue
            cursor.execute('''
                INSERT INTO user_progress (user_id, subject, knowledge_point, total_attempts, correct_attempts, last_attempt)
                VALUES (?, ?, ?, 1, ?, ?)
                ON CONFLICT(user_id, subject, knowledge_point) DO UPDATE SET
                    total_attempts = total_attempts + 1,
                    correct_attempts = correct_attempts + ?,
                    last_attempt = ?
            ''', (user_id, subject, kp, is_correct, now, is_correct, now))

        conn.commit(); conn.close()
        return jsonify({'success': True, 'is_correct': bool(is_correct), 'message': '答案已记录'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'提交答案失败: {str(e)}'}), 500

@app.route('/api/adaptive-questions', methods=['POST'])
def adaptive_questions():
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        subject = data.get('subject')
        grade = data.get('grade', '初二')
        limit = int(data.get('limit', 10))

        if not all([user_id, subject]):
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400

        questions = selector.select_questions(int(user_id), subject, grade, limit)
        return jsonify({'success': True, 'questions': questions, 'count': len(questions)})
    except Exception as e:
        return jsonify({'success': False, 'message': f'自适应出题失败: {str(e)}'}), 500

if __name__ == '__main__':
    print("📚 真实试卷获取系统启动中...")
    print("📡 服务地址: http://localhost:5006")
    print("🎯 功能: 试卷获取、解析、分析")
    app.run(host='0.0.0.0', port=5006, debug=True)
