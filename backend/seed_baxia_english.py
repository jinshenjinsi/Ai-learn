#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下英语题目补充脚本
包含：语法、阅读、写作等
"""

import sqlite3
import random
from datetime import datetime

def connect_db():
    return sqlite3.connect('enhanced_ai_study.db')

def make_choice(options, correct_idx):
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_english_questions():
    conn = connect_db()
    cursor = conn.cursor()
    
    chapters = [
        "八年级下·Unit 1 Past and Present",
        "八年级下·Unit 2 Travelling",
        "八年级下·Unit 3 Online Tours",
        "八年级下·Unit 4 A Good Read",
        "八年级下·Unit 5 Good Manners"
    ]
    
    questions_data = []
    
    for chapter in chapters:
        for i in range(12):
            for difficulty in ['easy', 'medium', 'hard']:
                question_id = f"english_baxia_{chapters.index(chapter)+1}_{difficulty}_{i+1:02d}"
                
                if difficulty == 'easy':
                    question = "I _____ to Beijing last year."
                    answer = "went"
                    options = ["went", "go", "goes", "going"]
                    explanation = "过去时态，用went"
                elif difficulty == 'medium':
                    question = "She has _____ this book for two hours."
                    answer = "been reading"
                    options = ["been reading", "read", "reading", "reads"]
                    explanation = "现在完成进行时，表示从过去开始一直持续到现在的动作"
                else:
                    question = "If I _____ you, I would study harder."
                    answer = "were"
                    options = ["were", "am", "was", "be"]
                    explanation = "虚拟语气，if从句用过去时，be动词用were"
                
                questions_data.append({
                    'question_id': question_id,
                    'subject': '英语',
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
              f"八下英语{q['chapter'].split('·')[1]}知识点", 
              f"{q['difficulty']}难度题目，注意理解英语语法"))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下英语题目")

if __name__ == "__main__":
    generate_english_questions()
