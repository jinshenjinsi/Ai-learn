#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI自习室增强数据库初始化脚本
基于ChatGPT提供的专业数据获取与导入方案
"""

import sqlite3
import os
import json
from datetime import datetime

class EnhancedDatabase:
    def __init__(self, db_path='enhanced_ai_study.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """初始化增强数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 读取数据库结构文件（基于当前文件路径构造绝对路径）
        base_dir = os.path.dirname(os.path.abspath(__file__))
        schema_file = os.path.normpath(os.path.join(base_dir, '../database/data_schema.sql'))
        if os.path.exists(schema_file):
            with open(schema_file, 'r', encoding='utf-8') as f:
                schema_sql = f.read()
            
            # 执行SQL语句（分割多个语句）
            statements = schema_sql.split(';')
            for statement in statements:
                statement = statement.strip()
                if statement:
                    try:
                        cursor.execute(statement)
                    except sqlite3.Error as e:
                        print(f"执行SQL语句时出错: {e}")
                        print(f"语句: {statement[:100]}...")
        
        conn.commit()
        conn.close()
        print(f"✅ 增强数据库初始化完成: {self.db_path}")
    
    def insert_sample_courses(self):
        """插入示例课程数据"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 示例课程数据
        sample_courses = [
            {
                'subject': '数学',
                'grade': '初中一年级',
                'grade_level': 'L3',
                'chapter': '第一章 有理数',
                'section': '1.1 正数和负数',
                'title': '正数和负数的概念',
                'content': '正数和负数是数学中的基本概念...',
                'knowledge_points': json.dumps(['正数概念', '负数概念', '数轴']),
                'difficulty': 'easy',
                'duration': 30
            },
            {
                'subject': '语文',
                'grade': '初中一年级',
                'grade_level': 'L3',
                'chapter': '第一单元 四季',
                'section': '1.1 春',
                'title': '朱自清《春》赏析',
                'content': '《春》是朱自清的一篇著名散文...',
                'knowledge_points': json.dumps(['散文阅读', '修辞手法', '情感表达']),
                'difficulty': 'medium',
                'duration': 45
            }
        ]
        
        for course in sample_courses:
            cursor.execute('''
                INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                course['subject'], course['grade'], course['grade_level'],
                course['chapter'], course['section'], course['title'],
                course['content'], course['knowledge_points'],
                course['difficulty'], course['duration']
            ))
        
        conn.commit()
        conn.close()
        print("✅ 示例课程数据插入完成")
    
    def insert_sample_questions(self):
        """插入示例题目数据"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 示例题目数据
        sample_questions = [
            {
                'question_id': 'MATH_L3_001',
                'subject': '数学',
                'grade': '初中一年级',
                'grade_level': 'L3',
                'source': '人教版教材',
                'chapter': '第一章 有理数',
                'knowledge_point': '正数和负数',
                'question_type': '选择题',
                'content': '下列各数中，哪些是正数，哪些是负数？-5, +3, 0, -1.2, +0.8',
                'options': json.dumps(['A. 正数：+3, +0.8；负数：-5, -1.2', 'B. 正数：+3；负数：-5, -1.2, +0.8', 'C. 正数：+3, +0.8, 0；负数：-5, -1.2', 'D. 正数：+3, +0.8, -5；负数：-1.2']),
                'answer': 'A',
                'difficulty': 'easy',
                'score': 5,
                'estimated_time': 3
            },
            {
                'question_id': 'CHINESE_L3_001',
                'subject': '语文',
                'grade': '初中一年级',
                'grade_level': 'L3',
                'source': '人教版教材',
                'chapter': '第一单元 四季',
                'knowledge_point': '散文阅读',
                'question_type': '简答题',
                'content': '朱自清在《春》中运用了哪些修辞手法？请举例说明。',
                'options': None,
                'answer': '比喻、拟人、排比等修辞手法。例如："小草偷偷地从土里钻出来"运用了拟人手法。',
                'difficulty': 'medium',
                'score': 10,
                'estimated_time': 8
            }
        ]
        
        for question in sample_questions:
            cursor.execute('''
                INSERT INTO questions (question_id, subject, grade, grade_level, source, chapter, knowledge_point, question_type, content, options, answer, difficulty, score, estimated_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                question['question_id'], question['subject'], question['grade'],
                question['grade_level'], question['source'], question['chapter'],
                question['knowledge_point'], question['question_type'],
                question['content'], question['options'], question['answer'],
                question['difficulty'], question['score'], question['estimated_time']
            ))
        
        conn.commit()
        conn.close()
        print("✅ 示例题目数据插入完成")
    
    def insert_sample_solutions(self):
        """插入示例解析数据"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 示例解析数据
        sample_solutions = [
            {
                'question_id': 'MATH_L3_001',
                'knowledge_points': json.dumps(['正数概念', '负数概念', '数的分类']),
                'step_by_step_solution': '1. 理解正数和负数的定义：正数是大于0的数，负数是小于0的数，0既不是正数也不是负数。\n2. 分析题目中的数：-5 < 0，是负数；+3 > 0，是正数；0 = 0，既不是正数也不是负数；-1.2 < 0，是负数；+0.8 > 0，是正数。\n3. 分类结果：正数有+3, +0.8；负数有-5, -1.2。',
                'key_concepts': '正数、负数、0的特殊性',
                'common_mistakes': '容易将0误认为是正数或负数',
                'tips': '记住：正数 > 0，负数 < 0，0既不是正数也不是负数',
                'ai_generated': True
            },
            {
                'question_id': 'CHINESE_L3_001',
                'knowledge_points': json.dumps(['修辞手法', '散文赏析', '语言表达']),
                'step_by_step_solution': '1. 仔细阅读《春》的文本，寻找修辞手法。\n2. 识别比喻：如"像牛毛，像花针，像细丝"比喻春雨的细密。\n3. 识别拟人：如"小草偷偷地从土里钻出来"赋予小草人的动作。\n4. 识别排比：如"山朗润起来了，水涨起来了，太阳的脸红起来了"形成排比句式。\n5. 识别修辞手法的作用：增强语言的表现力和感染力。',
                'key_concepts': '比喻、拟人、排比的定义和作用',
                'common_mistakes': '混淆不同的修辞手法',
                'tips': '从语言特点、表达效果等角度分析修辞手法',
                'ai_generated': True
            }
        ]
        
        for solution in sample_solutions:
            cursor.execute('''
                INSERT INTO solutions (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                solution['question_id'], solution['knowledge_points'],
                solution['step_by_step_solution'], solution['key_concepts'],
                solution['common_mistakes'], solution['tips'],
                solution['ai_generated']
            ))
        
        conn.commit()
        conn.close()
        print("✅ 示例解析数据插入完成")

def main():
    """主函数"""
    print("🚀 开始初始化AI自习室增强数据库...")
    
    # 创建数据库实例
    db = EnhancedDatabase()
    
    # 插入示例数据
    print("\n📚 插入示例课程数据...")
    db.insert_sample_courses()
    
    print("\n📝 插入示例题目数据...")
    db.insert_sample_questions()
    
    print("\n💡 插入示例解析数据...")
    db.insert_sample_solutions()
    
    print("\n✅ AI自习室增强数据库初始化完成！")
    print("📊 数据库包含：")
    print("   - 教材课程表 (courses)")
    print("   - 视频课程表 (video_courses)")
    print("   - 题库表 (questions)")
    print("   - 解析表 (solutions)")
    print("   - 知识点表 (knowledge_points)")
    print("   - 学习资源表 (learning_resources)")
    print("   - 用户学习记录表 (user_study_records)")

if __name__ == "__main__":
    main()

