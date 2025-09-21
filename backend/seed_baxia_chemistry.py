#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下化学题目补充脚本
包含：酸、碱、盐、金属、有机化合物等
"""

import sqlite3
import random
import uuid
from datetime import datetime

def connect_db():
    return sqlite3.connect('data/enhanced_ai_study.db')

def make_choice(options, correct_idx):
    """生成选择题选项"""
    return [f"{chr(65+i)}. {opt}" for i, opt in enumerate(options)]

def generate_chemistry_questions():
    """生成八下化学题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # 八下化学章节
    chapters = [
        "八年级下·第八章 酸和碱",
        "八年级下·第九章 盐 化肥", 
        "八年级下·第十章 金属和金属材料",
        "八年级下·第十一章 有机化合物",
        "八年级下·第十二章 化学与生活"
    ]
    
    questions_data = []
    
    # 第八章 酸和碱
    chapter = chapters[0]
    for i in range(12):  # 每个难度12题
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"chemistry_baxia_08_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：酸的性质
                question = "下列物质中，属于酸的是？"
                answer = "HCl"
                options = ["HCl", "NaOH", "NaCl", "CaO"]
                explanation = "HCl是盐酸，属于酸；NaOH是氢氧化钠，属于碱；NaCl是氯化钠，属于盐；CaO是氧化钙，属于氧化物"
                
            elif difficulty == 'medium':
                # 中等题：pH值
                question = "pH=7的溶液呈什么性？"
                answer = "中性"
                options = ["中性", "酸性", "碱性", "无法确定"]
                explanation = "pH=7时，溶液中H⁺浓度等于OH⁻浓度，溶液呈中性"
                
            else:  # hard
                # 难题：酸碱中和反应
                question = "盐酸与氢氧化钠反应的化学方程式是？"
                answer = "HCl + NaOH = NaCl + H₂O"
                options = ["HCl + NaOH = NaCl + H₂O", "HCl + NaOH = NaCl + H₂", "HCl + NaOH = NaCl + O₂", "HCl + NaOH = NaCl + H₂O₂"]
                explanation = "酸碱中和反应：HCl + NaOH = NaCl + H₂O，生成盐和水"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '化学',
                'grade': '初二',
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
    
    # 第九章 盐 化肥
    chapter = chapters[1]
    for i in range(12):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"chemistry_baxia_09_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：盐的定义
                question = "下列物质中，属于盐的是？"
                answer = "NaCl"
                options = ["NaCl", "HCl", "NaOH", "H₂O"]
                explanation = "NaCl是氯化钠，由金属离子Na⁺和酸根离子Cl⁻组成，属于盐"
                
            elif difficulty == 'medium':
                # 中等题：化肥分类
                question = "尿素[CO(NH₂)₂]属于什么肥料？"
                answer = "氮肥"
                options = ["氮肥", "磷肥", "钾肥", "复合肥"]
                explanation = "尿素含有氮元素，属于氮肥，能促进植物茎叶生长"
                
            else:  # hard
                # 难题：盐的制备
                question = "实验室制取氯化钠的方法是什么？"
                answer = "盐酸与氢氧化钠反应"
                options = ["盐酸与氢氧化钠反应", "氯气与钠反应", "氯化氢与钠反应", "氯化氢与氢氧化钠反应"]
                explanation = "实验室制取氯化钠：HCl + NaOH = NaCl + H₂O，这是酸碱中和反应"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '化学',
                'grade': '初二',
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
    
    # 第十章 金属和金属材料
    chapter = chapters[2]
    for i in range(12):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"chemistry_baxia_10_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：金属性质
                question = "下列性质中，属于金属共性的是？"
                answer = "导电性"
                options = ["导电性", "易溶于水", "都是固体", "都是银白色"]
                explanation = "金属具有导电性、导热性、延展性等共性，但并非所有金属都是固体或银白色"
                
            elif difficulty == 'medium':
                # 中等题：金属活动性
                question = "金属活动性顺序中，排在氢前面的金属有什么性质？"
                answer = "能与酸反应放出氢气"
                options = ["能与酸反应放出氢气", "不能与酸反应", "只能与强酸反应", "只能与弱酸反应"]
                explanation = "金属活动性顺序中，排在氢前面的金属能与酸反应放出氢气"
                
            else:  # hard
                # 难题：金属腐蚀
                question = "铁生锈的条件是什么？"
                answer = "与水和氧气同时接触"
                options = ["与水和氧气同时接触", "只与水接触", "只与氧气接触", "与二氧化碳接触"]
                explanation = "铁生锈需要同时满足两个条件：与水和氧气接触"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '化学',
                'grade': '初二',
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
    
    # 第十一章 有机化合物
    chapter = chapters[3]
    for i in range(12):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"chemistry_baxia_11_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：有机化合物定义
                question = "下列物质中，属于有机化合物的是？"
                answer = "CH₄"
                options = ["CH₄", "CO₂", "H₂O", "NaCl"]
                explanation = "CH₄（甲烷）是含有碳元素的化合物，属于有机化合物"
                
            elif difficulty == 'medium':
                # 中等题：烃类
                question = "甲烷的分子式是？"
                answer = "CH₄"
                options = ["CH₄", "C₂H₆", "C₃H₈", "C₄H₁₀"]
                explanation = "甲烷是最简单的烷烃，分子式为CH₄"
                
            else:  # hard
                # 难题：同分异构体
                question = "丁烷有几种同分异构体？"
                answer = "2种"
                options = ["2种", "3种", "4种", "5种"]
                explanation = "丁烷有正丁烷和异丁烷两种同分异构体"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '化学',
                'grade': '初二',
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
    
    # 第十二章 化学与生活
    chapter = chapters[4]
    for i in range(12):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"chemistry_baxia_12_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：营养素
                question = "下列营养素中，属于糖类的是？"
                answer = "淀粉"
                options = ["淀粉", "蛋白质", "脂肪", "维生素"]
                explanation = "淀粉是多糖，属于糖类营养素"
                
            elif difficulty == 'medium':
                # 中等题：食品添加剂
                question = "防腐剂的作用是什么？"
                answer = "防止食品腐败变质"
                options = ["防止食品腐败变质", "增加食品营养", "改善食品口感", "增加食品重量"]
                explanation = "防腐剂的主要作用是防止食品腐败变质，延长保质期"
                
            else:  # hard
                # 难题：环境污染
                question = "酸雨的主要成分是什么？"
                answer = "硫酸和硝酸"
                options = ["硫酸和硝酸", "盐酸和硝酸", "硫酸和盐酸", "碳酸和硝酸"]
                explanation = "酸雨主要由二氧化硫和氮氧化物与水反应生成硫酸和硝酸"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '化学',
                'grade': '初二',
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
            (question_id, subject, grade, grade_level, chapter, difficulty, content, options, answer, score, estimated_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            q['question_id'], q['subject'], q['grade'], q['grade_level'], q['chapter'], 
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
            f"八下化学{q['chapter'].split('·')[1]}知识点", 
            f"{q['difficulty']}难度题目，注意理解化学概念"
        ))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下化学题目")

if __name__ == "__main__":
    generate_chemistry_questions()
