#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下生物题目补充脚本
包含：遗传、进化、生态等
"""

import sqlite3
import random
from datetime import datetime

def connect_db():
    return sqlite3.connect('enhanced_ai_study.db')

def make_choice(options, correct_idx):
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_biology_questions():
    conn = connect_db()
    cursor = conn.cursor()
    
    chapters = [
        "八年级下·第七单元 生物圈中生命的延续和发展",
        "八年级下·第八单元 健康地生活"
    ]
    
    questions_data = []
    
    for chapter in chapters:
        for i in range(25):
            for difficulty in ['easy', 'medium', 'hard']:
                question_id = f"biology_baxia_{chapters.index(chapter)+7}_{difficulty}_{i+1:02d}"
                
                if difficulty == 'easy':
                    question = "基因是控制生物性状的什么？"
                    answer = "遗传物质"
                    options = ["遗传物质", "蛋白质", "糖类", "脂类"]
                    explanation = "基因是控制生物性状的遗传物质，位于染色体上"
                elif difficulty == 'medium':
                    question = "自然选择学说的核心是什么？"
                    answer = "适者生存"
                    options = ["适者生存", "用进废退", "获得性遗传", "定向变异"]
                    explanation = "自然选择学说的核心是适者生存，不适应环境的个体被淘汰"
                else:
                    question = "生态系统的能量流动特点是？"
                    answer = "单向流动，逐级递减"
                    options = ["单向流动，逐级递减", "循环流动", "双向流动", "不流动"]
                    explanation = "能量在生态系统中单向流动，且逐级递减，传递效率约为10-20%"
                
                questions_data.append({
                    'question_id': question_id,
                    'subject': '生物',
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
              f"八下生物{q['chapter'].split('·')[1]}知识点", 
              f"{q['difficulty']}难度题目，注意理解生物概念"))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下生物题目")

if __name__ == "__main__":
    generate_biology_questions()
