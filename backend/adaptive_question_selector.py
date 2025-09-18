#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自适应出题引擎
根据用户在 user_progress 的表现，动态选择题目难度与知识点
"""

import sqlite3
from typing import List, Dict, Any


class AdaptiveQuestionSelector:
    def __init__(self, db_path: str = 'enhanced_ai_study.db'):
        import os
        if not os.path.isabs(db_path):
            backend_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(backend_dir)
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path

    def _get_user_level(self, user_id: int, subject: str) -> str:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT COALESCE(SUM(correct_attempts),0), COALESCE(SUM(total_attempts),0)
            FROM user_progress WHERE user_id=? AND subject=?
        ''', (user_id, subject))
        row = cursor.fetchone() or (0, 0)
        conn.close()
        correct, total = row
        if total <= 0:
            return '初始'
        acc = correct / total
        if acc < 0.6:
            return '基础'
        if acc < 0.85:
            return '进阶'
        return '提升'

    def select_questions(self, user_id: int, subject: str, grade: str, limit: int = 10) -> List[Dict[str, Any]]:
        level = self._get_user_level(user_id, subject)
        difficulty_map = {
            '初始': ['easy'],
            '基础': ['easy', 'medium'],
            '进阶': ['medium'],
            '提升': ['medium', 'hard']
        }
        allowed = difficulty_map.get(level, ['medium'])

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        qmarks = ','.join('?' * len(allowed))
        params = [subject, grade, *allowed, limit]
        cursor.execute(f'''
            SELECT q.question_id, q.content, q.options, q.answer, q.difficulty, q.knowledge_point, q.question_type
            FROM questions q
            WHERE q.subject=? AND q.grade=? AND q.difficulty IN ({qmarks}) AND q.is_active=1
            GROUP BY q.question_id
            ORDER BY RANDOM() LIMIT ?
        ''', params)
        rows = cursor.fetchall()
        conn.close()
        result: List[Dict[str, Any]] = []
        import json
        for r in rows:
            opts = None
            if r['options']:
                try:
                    opts = json.loads(r['options'])
                except Exception:
                    opts = None
            result.append({
                'question_id': r['question_id'],
                'content': r['content'],
                'options': opts,
                'answer': r['answer'],
                'difficulty': r['difficulty'],
                'knowledge_point': r['knowledge_point'],
                'question_type': r['question_type']
            })
        return result


