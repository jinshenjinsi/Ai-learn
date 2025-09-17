#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复题目多样性脚本
删除过于相似的题目，重新生成多样化的题目
"""

import sqlite3
import random
import json
from datetime import datetime

def connect_db():
    import os
    # 连接到项目根目录的数据库文件
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(backend_dir)
    db_path = os.path.join(project_root, 'enhanced_ai_study.db')
    print(f"连接数据库: {db_path}")
    print(f"数据库文件存在: {os.path.exists(db_path)}")
    if os.path.exists(db_path):
        print(f"数据库文件大小: {os.path.getsize(db_path)}")
    return sqlite3.connect(db_path)

def make_choice(options, correct_idx):
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_diverse_math_questions():
    """生成多样化的数学题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # 测试数据库连接
    cursor.execute("SELECT COUNT(*) FROM questions")
    count_before = cursor.fetchone()[0]
    print(f"插入前题目总数: {count_before}")
    
    # 测试插入一条题目
    try:
        print("开始测试插入...")
        cursor.execute('''
            INSERT OR REPLACE INTO questions 
            (question_id, subject, grade_level, chapter, difficulty, content, options, answer, score, estimated_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('test_math_002', '数学', 'L4', '测试章节', 'easy', '测试题目2', '["A. 选项1", "B. 选项2"]', 'A', 5, 2))
        print("插入SQL执行完成")
        conn.commit()
        print("事务提交完成")
        cursor.execute("SELECT COUNT(*) FROM questions")
        count_test = cursor.fetchone()[0]
        print(f"测试插入后题目总数: {count_test}")
        
        if count_test > count_before:
            print("✅ 数据库连接正常，可以插入题目")
        else:
            print("❌ 数据库连接有问题，无法插入题目")
            return
    except Exception as e:
        print(f"❌ 测试插入失败: {e}")
        return
    
    # 删除现有的勾股定理题目
    cursor.execute("DELETE FROM questions WHERE subject='数学' AND chapter LIKE '%勾股定理%'")
    cursor.execute("DELETE FROM solutions WHERE question_id LIKE 'MATH_L4_PYTH_%'")
    cursor.execute("DELETE FROM solutions WHERE question_id LIKE 'math_pyth_%'")
    
    # 重新生成多样化的勾股定理题目
    questions_data = []
    
    # 勾股定理 - 多样化题目
    chapter = "八年级上·第一章 勾股定理"
    
    # 基础计算题
    for i in range(5):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_pyth_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：直接计算
                a, b = random.randint(3, 8), random.randint(3, 8)
                c = int((a*a + b*b)**0.5)
                question = f"直角三角形两直角边分别为{a}和{b}，求斜边长。"
                answer = str(c)
                options = [str(c), str(c+1), str(c-1), str(c+2)]
                explanation = f"根据勾股定理：斜边² = {a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，所以斜边 = {c}"
                
            elif difficulty == 'medium':
                # 中等题：应用题
                question = f"一根长{random.randint(10, 20)}米的竹竿，靠在墙上，竹竿下端离墙{random.randint(3, 8)}米，求竹竿上端离地面的高度。"
                ladder = random.randint(10, 20)
                base = random.randint(3, 8)
                height = int((ladder*ladder - base*base)**0.5)
                answer = f"{height}米"
                options = [f"{height}米", f"{height+1}米", f"{height-1}米", f"{height+2}米"]
                explanation = f"设高度为h，根据勾股定理：{ladder}² = {base}² + h²，所以h = √({ladder}² - {base}²) = √({ladder*ladder} - {base*base}) = {height}"
                
            else:  # hard
                # 难题：综合题
                question = f"在等腰直角三角形中，斜边长为{random.randint(10, 20)}，求两直角边的长度。"
                c = random.randint(10, 20)
                a = int(c / (2**0.5))
                answer = f"{a}"
                options = [f"{a}", f"{a+1}", f"{a-1}", f"{a+2}"]
                explanation = f"设直角边为a，根据勾股定理：a² + a² = {c}²，所以2a² = {c*c}，a = {c}/√2 = {a}"
            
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
    
    # 勾股定理逆定理
    for i in range(5):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_pyth_inv_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                question = "下列各组数中，能构成直角三角形的是？"
                answer = "3, 4, 5"
                options = ["3, 4, 5", "2, 3, 4", "1, 2, 3", "4, 5, 6"]
                explanation = "3² + 4² = 9 + 16 = 25 = 5²，所以3, 4, 5能构成直角三角形"
                
            elif difficulty == 'medium':
                question = "判断：边长为6, 8, 10的三角形是直角三角形。"
                answer = "是"
                options = ["是", "不是", "无法确定", "条件不足"]
                explanation = "6² + 8² = 36 + 64 = 100 = 10²，所以是直角三角形"
                
            else:
                question = "在△ABC中，a=7, b=24, c=25，判断△ABC的形状。"
                answer = "直角三角形"
                options = ["直角三角形", "锐角三角形", "钝角三角形", "无法确定"]
                explanation = "7² + 24² = 49 + 576 = 625 = 25²，所以是直角三角形"
            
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
    
    # 勾股定理应用
    for i in range(5):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"math_pyth_app_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                question = "勾股定理的几何意义是什么？"
                answer = "直角三角形两直角边上正方形面积之和等于斜边上正方形面积"
                options = ["直角三角形两直角边上正方形面积之和等于斜边上正方形面积", "直角三角形面积等于两直角边乘积的一半", "直角三角形斜边最长", "直角三角形内角和为180°"]
                explanation = "勾股定理的几何意义：直角三角形两直角边上正方形面积之和等于斜边上正方形面积"
                
            elif difficulty == 'medium':
                question = "利用勾股定理可以解决什么问题？"
                answer = "求直角三角形的边长"
                options = ["求直角三角形的边长", "求三角形的面积", "求三角形的角度", "求三角形的周长"]
                explanation = "勾股定理主要用于求直角三角形的边长，特别是已知两边求第三边"
                
            else:
                question = "在坐标系中，点A(0,0)和点B(3,4)之间的距离是？"
                answer = "5"
                options = ["5", "7", "12", "25"]
                explanation = "根据两点间距离公式：d = √[(3-0)² + (4-0)²] = √(9+16) = √25 = 5"
            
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
    print(f"准备插入 {len(questions_data)} 道题目...")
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
                f"勾股定理知识点", 
                f"{q['difficulty']}难度题目，注意理解勾股定理的应用"
            ))
            if i % 10 == 0:
                print(f"已插入 {i+1} 道题目...")
        except Exception as e:
            print(f"插入第 {i+1} 道题目时出错: {e}")
            print(f"题目ID: {q['question_id']}")
    
    conn.commit()
    conn.close()
    print(f"✅ 成功生成 {len(questions_data)} 道多样化的勾股定理题目")

if __name__ == "__main__":
    generate_diverse_math_questions()
