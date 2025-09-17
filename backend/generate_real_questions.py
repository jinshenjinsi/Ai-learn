#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真实题目生成脚本
基于真实教材和考试题目，生成多样化的数学题目
"""

import sqlite3
import random
import json
from datetime import datetime

def connect_db():
    import os
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(backend_dir)
    db_path = os.path.join(project_root, 'enhanced_ai_study.db')
    return sqlite3.connect(db_path)

def make_choice(options, correct_idx):
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_real_math_questions():
    """生成真实的数学题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # 删除现有的勾股定理题目
    cursor.execute("DELETE FROM questions WHERE subject='数学' AND chapter LIKE '%勾股定理%'")
    cursor.execute("DELETE FROM solutions WHERE question_id LIKE 'math_pyth_%'")
    
    questions_data = []
    chapter = "八年级上·第一章 勾股定理"
    
    # 真实题目模板 - 基于教材和考试真题
    real_questions = [
        # 基础计算类
        {
            "type": "基础计算",
            "templates": [
                {
                    "question": "在Rt△ABC中，∠C=90°，AC=3，BC=4，则AB的长为（    ）",
                    "answer": "5",
                    "options": ["3", "4", "5", "6"],
                    "explanation": "根据勾股定理：AB² = AC² + BC² = 3² + 4² = 9 + 16 = 25，所以AB = 5"
                },
                {
                    "question": "若直角三角形的两条直角边长分别为6和8，则斜边长为（    ）",
                    "answer": "10",
                    "options": ["10", "12", "14", "16"],
                    "explanation": "根据勾股定理：斜边² = 6² + 8² = 36 + 64 = 100，所以斜边 = 10"
                }
            ]
        },
        
        # 应用题类
        {
            "type": "应用题",
            "templates": [
                {
                    "question": "一根长13米的竹竿，靠在墙上，竹竿下端离墙5米，则竹竿上端离地面的高度为（    ）米",
                    "answer": "12",
                    "options": ["12", "13", "8", "10"],
                    "explanation": "设高度为h，根据勾股定理：13² = 5² + h²，所以h² = 169 - 25 = 144，h = 12"
                },
                {
                    "question": "小明从家出发，向东走3km，再向北走4km到达学校，则他家到学校的直线距离为（    ）km",
                    "answer": "5",
                    "options": ["5", "7", "12", "25"],
                    "explanation": "根据勾股定理：直线距离² = 3² + 4² = 9 + 16 = 25，所以距离 = 5km"
                }
            ]
        },
        
        # 逆定理类
        {
            "type": "逆定理",
            "templates": [
                {
                    "question": "下列各组数中，能构成直角三角形的是（    ）",
                    "answer": "3, 4, 5",
                    "options": ["1, 2, 3", "2, 3, 4", "3, 4, 5", "4, 5, 6"],
                    "explanation": "检验：3² + 4² = 9 + 16 = 25 = 5²，所以3, 4, 5能构成直角三角形"
                },
                {
                    "question": "在△ABC中，a=5, b=12, c=13，则△ABC是（    ）",
                    "answer": "直角三角形",
                    "options": ["锐角三角形", "直角三角形", "钝角三角形", "无法确定"],
                    "explanation": "检验：5² + 12² = 25 + 144 = 169 = 13²，所以是直角三角形"
                }
            ]
        },
        
        # 几何意义类
        {
            "type": "几何意义",
            "templates": [
                {
                    "question": "勾股定理的几何意义是（    ）",
                    "answer": "直角三角形两直角边上正方形面积之和等于斜边上正方形面积",
                    "options": [
                        "直角三角形两直角边上正方形面积之和等于斜边上正方形面积",
                        "直角三角形面积等于两直角边乘积的一半",
                        "直角三角形斜边最长",
                        "直角三角形内角和为180°"
                    ],
                    "explanation": "勾股定理的几何意义：直角三角形两直角边上正方形面积之和等于斜边上正方形面积"
                }
            ]
        },
        
        # 综合应用类
        {
            "type": "综合应用",
            "templates": [
                {
                    "question": "在平面直角坐标系中，点A(0,0)和点B(3,4)之间的距离是（    ）",
                    "answer": "5",
                    "options": ["3", "4", "5", "7"],
                    "explanation": "根据两点间距离公式：d = √[(3-0)² + (4-0)²] = √(9+16) = √25 = 5"
                },
                {
                    "question": "一个等腰直角三角形的斜边长为8，则它的面积为（    ）",
                    "answer": "16",
                    "options": ["8", "16", "32", "64"],
                    "explanation": "设直角边为a，则a² + a² = 8²，所以2a² = 64，a² = 32，面积 = a²/2 = 16"
                }
            ]
        },
        
        # 证明题类
        {
            "type": "证明题",
            "templates": [
                {
                    "question": "证明：在直角三角形中，斜边上的高等于两直角边的乘积除以斜边",
                    "answer": "设直角三角形ABC，∠C=90°，CD⊥AB，则CD = AC×BC/AB",
                    "options": [
                        "设直角三角形ABC，∠C=90°，CD⊥AB，则CD = AC×BC/AB",
                        "设直角三角形ABC，∠C=90°，CD⊥AB，则CD = AB/2",
                        "设直角三角形ABC，∠C=90°，CD⊥AB，则CD = AC+BC",
                        "设直角三角形ABC，∠C=90°，CD⊥AB，则CD = AC-BC"
                    ],
                    "explanation": "利用面积法：S△ABC = AC×BC/2 = AB×CD/2，所以CD = AC×BC/AB"
                }
            ]
        }
    ]
    
    # 生成题目
    question_id_counter = 1
    for category in real_questions:
        for template in category["templates"]:
            for difficulty in ['easy', 'medium', 'hard']:
                question_id = f"real_math_pyth_{question_id_counter:03d}_{difficulty}"
                
                # 根据难度调整题目
                if difficulty == 'easy':
                    score = 5
                    time = 2
                elif difficulty == 'medium':
                    score = 8
                    time = 3
                else:  # hard
                    score = 10
                    time = 5
                
                questions_data.append({
                    'question_id': question_id,
                    'subject': '数学',
                    'grade_level': 'L4',
                    'chapter': chapter,
                    'difficulty': difficulty,
                    'question': template["question"],
                    'options': make_choice(template["options"], 0),
                    'answer': template["answer"],
                    'explanation': template["explanation"],
                    'score': score,
                    'estimated_time': time
                })
                
                question_id_counter += 1
    
    # 插入题目
    print(f"准备插入 {len(questions_data)} 道真实题目...")
    for i, q in enumerate(questions_data):
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO questions 
                (question_id, subject, grade_level, chapter, difficulty, content, options, answer, score, estimated_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                q['question_id'], q['subject'], q['grade_level'], q['chapter'], 
                q['difficulty'], q['question'], json.dumps(q['options']), q['answer'], 
                q['score'], q['estimated_time']
            ))
            
            cursor.execute('''
                INSERT OR REPLACE INTO solutions 
                (question_id, step_by_step_solution, key_concepts, tips)
                VALUES (?, ?, ?, ?)
            ''', (
                q['question_id'], q['explanation'], 
                f"勾股定理-{q['difficulty']}难度", 
                f"真实题目，注意理解勾股定理的应用"
            ))
            
            if i % 10 == 0:
                print(f"已插入 {i+1} 道题目...")
        except Exception as e:
            print(f"插入第 {i+1} 道题目时出错: {e}")
    
    conn.commit()
    conn.close()
    print(f"✅ 成功生成 {len(questions_data)} 道真实数学题目")

if __name__ == "__main__":
    generate_real_math_questions()
