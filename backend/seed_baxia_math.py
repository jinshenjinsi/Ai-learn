#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下数学题目补充脚本
包含：二次根式、勾股定理、平行四边形、一次函数、数据的分析等
"""

import sqlite3
import random
import uuid
from datetime import datetime

def connect_db():
    return sqlite3.connect('enhanced_ai_study.db')

def make_choice(options, correct_idx):
    """生成选择题选项"""
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_math_questions():
    """生成八下数学题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # 八下数学章节
    chapters = [
        "八年级下·第十六章 二次根式",
        "八年级下·第十七章 勾股定理", 
        "八年级下·第十八章 平行四边形",
        "八年级下·第十九章 一次函数",
        "八年级下·第二十章 数据的分析"
    ]
    
    questions_data = []
    
    # 第十六章 二次根式
    chapter = chapters[0]
    for i in range(20):  # 每个难度20题
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_baxia_16_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：基本运算
                a, b = random.randint(1, 10), random.randint(1, 10)
                question = f"计算：√{a*a} + √{b*b} = ?"
                answer = str(a + b)
                options = [str(a + b), str(a - b), str(a * b), str(a + b + 1)]
                explanation = f"√{a*a} = {a}, √{b*b} = {b}, 所以 {a} + {b} = {a + b}"
                
            elif difficulty == 'medium':
                # 中等题：化简
                a, b = random.randint(2, 8), random.randint(2, 8)
                question = f"化简：√({a*a} × {b}) = ?"
                answer = f"{a}√{b}"
                options = [f"{a}√{b}", f"{a*b}", f"√{a*a*b}", f"{a}√{b*b}"]
                explanation = f"√({a*a} × {b}) = √{a*a} × √{b} = {a}√{b}"
                
            else:  # hard
                # 难题：复合运算
                a, b, c = random.randint(2, 5), random.randint(2, 5), random.randint(2, 5)
                question = f"计算：(√{a} + √{b})² - 2√{a*b} = ?"
                answer = str(a + b)
                options = [str(a + b), str(a - b), str(2*a + 2*b), str(a*b)]
                explanation = f"(√{a} + √{b})² = a + 2√{a*b} + b, 所以原式 = a + 2√{a*b} + b - 2√{a*b} = a + b = {a + b}"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '数学',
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
    
    # 第十七章 勾股定理
    chapter = chapters[1]
    for i in range(20):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_baxia_17_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：3-4-5直角三角形
                question = "在直角三角形中，两直角边分别为3和4，求斜边长。"
                answer = "5"
                options = ["5", "6", "7", "8"]
                explanation = "根据勾股定理：斜边² = 3² + 4² = 9 + 16 = 25，所以斜边 = 5"
                
            elif difficulty == 'medium':
                # 中等题：一般直角三角形
                a, b = random.randint(3, 8), random.randint(3, 8)
                c = int((a*a + b*b)**0.5)
                question = f"在直角三角形中，两直角边分别为{a}和{b}，求斜边长。"
                answer = str(c)
                options = [str(c), str(c+1), str(c-1), str(c+2)]
                explanation = f"根据勾股定理：斜边² = {a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，所以斜边 = {c}"
                
            else:  # hard
                # 难题：勾股定理逆定理
                a, b, c = 5, 12, 13
                question = f"三角形三边长分别为{a}、{b}、{c}，判断是否为直角三角形。"
                answer = "是"
                options = ["是", "不是", "无法确定", "条件不足"]
                explanation = f"检验：{a}² + {b}² = {a*a} + {b*b} = {a*a + b*b} = {c}²，所以是直角三角形"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '数学',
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
    
    # 第十八章 平行四边形
    chapter = chapters[2]
    for i in range(20):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_baxia_18_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：平行四边形性质
                question = "平行四边形的对角线有什么性质？"
                answer = "互相平分"
                options = ["互相平分", "互相垂直", "相等", "平行"]
                explanation = "平行四边形的对角线互相平分，这是平行四边形的重要性质之一"
                
            elif difficulty == 'medium':
                # 中等题：平行四边形判定
                question = "下列条件中，能判定四边形是平行四边形的是？"
                answer = "两组对边分别平行"
                options = ["两组对边分别平行", "一组对边平行", "对角线相等", "四个角都是直角"]
                explanation = "两组对边分别平行是平行四边形的定义，也是最基本的判定方法"
                
            else:  # hard
                # 难题：平行四边形综合
                question = "在平行四边形ABCD中，对角线AC和BD相交于点O，若AO=3，BO=4，求平行四边形ABCD的周长。"
                answer = "20"
                options = ["20", "24", "28", "32"]
                explanation = "因为对角线互相平分，所以AB=BC=CD=DA=5，周长=4×5=20"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '数学',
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
    
    # 第十九章 一次函数
    chapter = chapters[3]
    for i in range(20):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_baxia_19_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：一次函数定义
                question = "下列函数中，哪些是一次函数？"
                answer = "y = 2x + 3"
                options = ["y = 2x + 3", "y = x²", "y = 1/x", "y = √x"]
                explanation = "一次函数的一般形式是y = kx + b（k≠0），只有y = 2x + 3符合"
                
            elif difficulty == 'medium':
                # 中等题：一次函数图像
                question = "一次函数y = 2x - 1的图像经过哪些象限？"
                answer = "第一、三、四象限"
                options = ["第一、三、四象限", "第一、二、三象限", "第二、三、四象限", "第一、二、四象限"]
                explanation = "k=2>0，b=-1<0，所以图像经过第一、三、四象限"
                
            else:  # hard
                # 难题：一次函数应用题
                question = "某商店销售一种商品，每件进价20元，售价30元。设销售x件，利润为y元，写出y与x的函数关系式。"
                answer = "y = 10x"
                options = ["y = 10x", "y = 20x", "y = 30x", "y = 50x"]
                explanation = "每件利润=售价-进价=30-20=10元，所以y=10x"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '数学',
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
    
    # 第二十章 数据的分析
    chapter = chapters[4]
    for i in range(20):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_baxia_20_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：平均数
                question = "数据1, 2, 3, 4, 5的平均数是多少？"
                answer = "3"
                options = ["3", "4", "5", "6"]
                explanation = "平均数 = (1+2+3+4+5) ÷ 5 = 15 ÷ 5 = 3"
                
            elif difficulty == 'medium':
                # 中等题：中位数
                question = "数据2, 4, 6, 8, 10, 12的中位数是多少？"
                answer = "7"
                options = ["7", "8", "6", "10"]
                explanation = "数据个数为偶数，中位数是中间两个数的平均数：(6+8)÷2=7"
                
            else:  # hard
                # 难题：方差
                question = "数据1, 3, 5, 7, 9的方差是多少？"
                answer = "8"
                options = ["8", "6", "10", "12"]
                explanation = "平均数=5，方差=[(1-5)²+(3-5)²+(5-5)²+(7-5)²+(9-5)²]÷5=[16+4+0+4+16]÷5=8"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '数学',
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
    
    # 插入题目
    for q in questions_data:
        cursor.execute('''
            INSERT OR REPLACE INTO questions 
            (question_id, subject, grade_level, chapter, difficulty, content, options, answer, score, estimated_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            q['question_id'], q['subject'], q['grade_level'], q['chapter'], 
            q['difficulty'], q['question'], str(q['options']), q['answer'], 
            q['score'], q['estimated_time']
        ))
        
        # 插入解答
        cursor.execute('''
            INSERT OR REPLACE INTO solutions 
            (question_id, step_by_step_solution, key_concepts, tips)
            VALUES (?, ?, ?, ?)
        ''', (
            q['question_id'], q['explanation'], 
            f"八下数学{q['chapter'].split('·')[1]}知识点", 
            f"{q['difficulty']}难度题目，注意理解概念"
        ))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下数学题目")

if __name__ == "__main__":
    generate_math_questions()
