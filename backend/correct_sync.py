#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
正确的教材同步数据生成脚本
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'enhanced_ai_study.db')

def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 清空数据
    cursor.execute("DELETE FROM courses")
    cursor.execute("DELETE FROM questions")
    
    # 生成L4数学的章节
    chapters = [
        '第十一章 三角形',
        '第十二章 全等三角形', 
        '第十三章 轴对称',
        '第十四章 整式的乘法与因式分解',
        '第十五章 分式',
        '第十六章 二次根式',
        '第十七章 勾股定理',
        '第十八章 平行四边形',
        '第十九章 一次函数',
        '第二十章 数据的分析'
    ]
    
    courses_added = 0
    questions_added = 0
    
    for chapter in chapters:
        # 添加2门课程
        for course_type in ['基础', '应用']:
            cursor.execute("""
                INSERT INTO courses (
                    subject, grade, grade_level, chapter, section, title, 
                    content, knowledge_points, resources, difficulty, duration, is_active, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                '数学', '初二', 'L4', chapter,
                f"{chapter}{course_type}", f"学习{chapter}的{course_type}内容",
                f"{chapter}{course_type},{chapter}知识点", "", "medium", 45, 1,
                datetime.now().isoformat(), datetime.now().isoformat()
            ))
            courses_added += 1
        
        # 添加3道题目
        for i in range(3):
            question_id = f"数学_L4_{chapter}_{i+1}_{int(datetime.now().timestamp())}"
            cursor.execute("""
                INSERT INTO questions (
                    question_id, subject, grade, grade_level, chapter, knowledge_point,
                    question_type, content, options, answer, difficulty, hint
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question_id, '数学', '初二', 'L4', chapter,
                f"{chapter}知识点", "选择题", f"关于{chapter}的题目{i+1}",
                '["选项A", "选项B", "选项C", "选项D"]', "A", "medium", f"{chapter}相关提示"
            ))
            questions_added += 1
    
    conn.commit()
    conn.close()
    
    print(f"✅ 生成完成! 课程: {courses_added}, 题目: {questions_added}")

if __name__ == '__main__':
    main()
