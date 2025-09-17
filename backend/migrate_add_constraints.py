#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一次性数据库迁移脚本：为题库添加唯一约束并清理重复数据。
- 统一为 questions.question_id 设置 PRIMARY KEY
- 统一为 solutions.question_id 设置 PRIMARY KEY（并作为外键参照 questions）
- 对历史重复数据做去重保留“最新一条”（rowid 最大）
- 为题目文本加弱唯一约束，减少重复插入（可按需注释）

可反复执行，采用“创建临时表 -> 导入去重数据 -> 替换”的方式，适配SQLite。
"""
import os
import sqlite3

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(PROJECT_ROOT, 'enhanced_ai_study.db')

def table_exists(cur: sqlite3.Cursor, name: str) -> bool:
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (name,))
    return cur.fetchone() is not None

def migrate_questions(conn: sqlite3.Connection):
    cur = conn.cursor()
    if not table_exists(cur, 'questions'):
        print('questions 不存在，跳过')
        return

    # 读取原表列定义
    # 直接创建带主键与弱唯一的新表
    cur.execute('''
        CREATE TABLE IF NOT EXISTS questions_new (
            question_id VARCHAR(50) PRIMARY KEY,
            subject TEXT,
            grade TEXT,
            grade_level TEXT,
            source TEXT,
            exam_year INTEGER,
            exam_type TEXT,
            chapter TEXT,
            knowledge_point TEXT,
            question_type TEXT,
            content TEXT,
            options TEXT,
            answer TEXT,
            difficulty TEXT,
            score INTEGER,
            estimated_time INTEGER,
            hint TEXT,
            is_active INTEGER DEFAULT 1,
            UNIQUE (grade_level, subject, chapter, difficulty, content)
        )
    ''')

    # 将原表数据按 question_id 去重，保留 rowid 最大的一条
    cur.execute('''
        INSERT OR REPLACE INTO questions_new (
            question_id, subject, grade, grade_level, source, exam_year, exam_type, chapter, knowledge_point,
            question_type, content, options, answer, difficulty, score, estimated_time, hint, is_active
        )
        SELECT q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type, q.chapter, q.knowledge_point,
               q.question_type, q.content, q.options, q.answer, q.difficulty, q.score, q.estimated_time, q.hint, q.is_active
        FROM questions q
        JOIN (
            SELECT question_id, MAX(rowid) AS maxid
            FROM questions
            GROUP BY question_id
        ) t ON q.question_id = t.question_id AND q.rowid = t.maxid
    ''')

    cur.execute('ALTER TABLE questions RENAME TO questions_backup')
    cur.execute('ALTER TABLE questions_new RENAME TO questions')
    conn.commit()
    print('✅ questions 表已迁移（主键/去重/弱唯一）')

def migrate_solutions(conn: sqlite3.Connection):
    cur = conn.cursor()
    if not table_exists(cur, 'solutions'):
        print('solutions 不存在，创建空表')
        cur.execute('''
            CREATE TABLE solutions (
                question_id VARCHAR(50) PRIMARY KEY,
                knowledge_points TEXT,
                step_by_step_solution TEXT,
                key_concepts TEXT,
                common_mistakes TEXT,
                tips TEXT,
                ai_generated INTEGER DEFAULT 1,
                rating INTEGER DEFAULT 0,
                FOREIGN KEY (question_id) REFERENCES questions(question_id) ON DELETE CASCADE
            )
        ''')
        conn.commit()
        return

    # 创建新表带主键/外键
    cur.execute('''
        CREATE TABLE IF NOT EXISTS solutions_new (
            question_id VARCHAR(50) PRIMARY KEY,
            knowledge_points TEXT,
            step_by_step_solution TEXT,
            key_concepts TEXT,
            common_mistakes TEXT,
            tips TEXT,
            ai_generated INTEGER DEFAULT 1,
            rating INTEGER DEFAULT 0,
            FOREIGN KEY (question_id) REFERENCES questions(question_id) ON DELETE CASCADE
        )
    ''')

    # 去重：同一 question_id 只保留 rowid 最大的一条
    cur.execute('''
        INSERT OR REPLACE INTO solutions_new (
            question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated, rating
        )
        SELECT s.question_id, s.knowledge_points, s.step_by_step_solution, s.key_concepts, s.common_mistakes, s.tips, s.ai_generated, s.rating
        FROM solutions s
        JOIN (
            SELECT question_id, MAX(rowid) AS maxid
            FROM solutions
            GROUP BY question_id
        ) t ON s.question_id = t.question_id AND s.rowid = t.maxid
    ''')

    cur.execute('ALTER TABLE solutions RENAME TO solutions_backup')
    cur.execute('ALTER TABLE solutions_new RENAME TO solutions')
    conn.commit()
    print('✅ solutions 表已迁移（主键/去重/外键）')

def main():
    conn = sqlite3.connect(DB_PATH)
    try:
        migrate_questions(conn)
        migrate_solutions(conn)
        print('🎉 迁移完成')
    finally:
        conn.close()

if __name__ == '__main__':
    main()




