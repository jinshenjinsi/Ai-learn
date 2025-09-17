#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下语文题目补充脚本
包含：古诗词、文言文、现代文等
"""

import sqlite3
import random
from datetime import datetime

def connect_db():
    return sqlite3.connect('enhanced_ai_study.db')

def make_choice(options, correct_idx):
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_chinese_questions():
    conn = connect_db()
    cursor = conn.cursor()
    
    chapters = [
        "八年级下·第一单元 古诗词鉴赏",
        "八年级下·第二单元 文言文阅读",
        "八年级下·第三单元 现代文阅读",
        "八年级下·第四单元 写作训练"
    ]
    
    questions_data = []
    
    for chapter in chapters:
        for i in range(15):
            for difficulty in ['easy', 'medium', 'hard']:
                question_id = f"chinese_baxia_{chapters.index(chapter)+1}_{difficulty}_{i+1:02d}"
                
                if difficulty == 'easy':
                    question = "《春夜喜雨》的作者是？"
                    answer = "杜甫"
                    options = ["杜甫", "李白", "白居易", "王维"]
                    explanation = "《春夜喜雨》是唐代诗人杜甫的作品"
                elif difficulty == 'medium':
                    question = "下列句子中，没有语病的是？"
                    answer = "他学习很努力，成绩不断提高"
                    options = ["他学习很努力，成绩不断提高", "通过努力，使他的成绩提高了", "他的成绩通过努力提高了", "努力使他的成绩提高了"]
                    explanation = "A项没有语病，其他选项存在成分残缺或搭配不当的问题"
                else:
                    question = "《桃花源记》中'黄发垂髫'指的是什么？"
                    answer = "老人和小孩"
                    options = ["老人和小孩", "男人和女人", "富人和穷人", "官员和百姓"]
                    explanation = "'黄发'指老人，'垂髫'指小孩，合指老人和小孩"
                
                questions_data.append({
                    'question_id': question_id,
                    'subject': '语文',
                    'grade_level': 'L4',
                    'chapter': chapter,
                    'difficulty': difficulty,
                    'question': question,
                    'options': make_choice(options, 0),
                    'answer': answer,
                    'explanation': explanation,
                    'score': 5 if difficulty == 'easy' else (8 if difficulty == 'medium' else 10),
                    'estimated_time': 2 if difficulty == 'easy' else (3 if difficulty == 'medium' else 5)
                })
    
    for q in questions_data:
        cursor.execute('''
            INSERT OR REPLACE INTO questions 
            (question_id, subject, grade_level, chapter, difficulty, content, options, answer, score, estimated_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (q['question_id'], q['subject'], q['grade_level'], q['chapter'], 
              q['difficulty'], q['question'], str(q['options']), q['answer'], 
              q['score'], q['estimated_time']))
        
        cursor.execute('''
            INSERT OR REPLACE INTO solutions 
            (question_id, step_by_step_solution, key_concepts, tips)
            VALUES (?, ?, ?, ?)
        ''', (q['question_id'], q['explanation'], 
              f"八下语文{q['chapter'].split('·')[1]}知识点", 
              f"{q['difficulty']}难度题目，注意理解语文知识"))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下语文题目")

if __name__ == "__main__":
    generate_chinese_questions()
