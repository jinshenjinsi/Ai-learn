#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八下物理题目补充脚本
包含：力、压强、浮力、功和机械能、简单机械等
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

def generate_physics_questions():
    """生成八下物理题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # 八下物理章节
    chapters = [
        "八年级下·第七章 力",
        "八年级下·第八章 运动和力", 
        "八年级下·第九章 压强",
        "八年级下·第十章 浮力",
        "八年级下·第十一章 功和机械能",
        "八年级下·第十二章 简单机械"
    ]
    
    questions_data = []
    
    # 第七章 力
    chapter = chapters[0]
    for i in range(15):  # 每个难度15题
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_07_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：力的基本概念
                question = "下列关于力的说法正确的是？"
                answer = "力是物体对物体的作用"
                options = ["力是物体对物体的作用", "力可以脱离物体存在", "力只有大小没有方向", "力不需要施力物体"]
                explanation = "力是物体对物体的作用，有大小、方向、作用点三要素，不能脱离物体存在"
                
            elif difficulty == 'medium':
                # 中等题：力的合成
                question = "两个大小相等的力，夹角为60°时，合力的大小是？"
                answer = "等于单个力的大小"
                options = ["等于单个力的大小", "大于单个力的大小", "小于单个力的大小", "无法确定"]
                explanation = "当两个大小相等的力夹角为60°时，合力F = 2F₁cos30° = F₁√3，约等于单个力的大小"
                
            else:  # hard
                # 难题：力的分解
                question = "一个10N的力与水平方向成30°角，求水平分力的大小。"
                answer = "8.66N"
                options = ["8.66N", "5N", "10N", "17.32N"]
                explanation = "水平分力Fₓ = Fcos30° = 10 × 0.866 = 8.66N"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
    
    # 第八章 运动和力
    chapter = chapters[1]
    for i in range(15):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_08_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：牛顿第一定律
                question = "牛顿第一定律的内容是？"
                answer = "物体在不受外力作用时保持静止或匀速直线运动状态"
                options = ["物体在不受外力作用时保持静止或匀速直线运动状态", "力是改变物体运动状态的原因", "作用力与反作用力大小相等", "物体质量越大惯性越大"]
                explanation = "牛顿第一定律（惯性定律）：物体在不受外力作用时，保持静止或匀速直线运动状态"
                
            elif difficulty == 'medium':
                # 中等题：摩擦力
                question = "滑动摩擦力的大小与什么因素有关？"
                answer = "正压力和接触面粗糙程度"
                options = ["正压力和接触面粗糙程度", "物体运动速度", "接触面积大小", "物体质量"]
                explanation = "滑动摩擦力f = μN，其中μ是动摩擦因数（与接触面粗糙程度有关），N是正压力"
                
            else:  # hard
                # 难题：牛顿第二定律应用
                question = "质量为2kg的物体受到10N的力作用，求物体的加速度。"
                answer = "5m/s²"
                options = ["5m/s²", "2m/s²", "10m/s²", "20m/s²"]
                explanation = "根据牛顿第二定律F=ma，a=F/m=10N/2kg=5m/s²"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
    
    # 第九章 压强
    chapter = chapters[2]
    for i in range(15):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_09_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：压强定义
                question = "压强的定义是？"
                answer = "单位面积上受到的压力"
                options = ["单位面积上受到的压力", "物体受到的总压力", "压力与面积的乘积", "压力与重力的比值"]
                explanation = "压强p = F/S，表示单位面积上受到的压力"
                
            elif difficulty == 'medium':
                # 中等题：液体压强
                question = "液体压强公式p=ρgh中，h表示什么？"
                answer = "液体的深度"
                options = ["液体的深度", "液体的高度", "液体的厚度", "液体的长度"]
                explanation = "在液体压强公式p=ρgh中，h表示液体中某点到液面的深度"
                
            else:  # hard
                # 难题：压强计算
                question = "一个边长为10cm的正方体，质量为5kg，放在水平桌面上，求对桌面的压强。"
                answer = "4900Pa"
                options = ["4900Pa", "500Pa", "490Pa", "49Pa"]
                explanation = "压力F=mg=5×9.8=49N，面积S=0.1×0.1=0.01m²，压强p=F/S=49/0.01=4900Pa"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
    
    # 第十章 浮力
    chapter = chapters[3]
    for i in range(15):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_10_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：阿基米德原理
                question = "阿基米德原理的内容是？"
                answer = "浸在液体中的物体受到向上的浮力，浮力大小等于排开液体的重力"
                options = ["浸在液体中的物体受到向上的浮力，浮力大小等于排开液体的重力", "浮力与物体密度有关", "浮力与物体形状有关", "浮力与液体温度有关"]
                explanation = "阿基米德原理：浸在液体中的物体受到向上的浮力，浮力大小等于排开液体的重力"
                
            elif difficulty == 'medium':
                # 中等题：浮力计算
                question = "体积为0.001m³的物体完全浸没在水中，求受到的浮力。"
                answer = "9.8N"
                options = ["9.8N", "1N", "0.98N", "98N"]
                explanation = "F浮=ρ液gV排=1000×9.8×0.001=9.8N"
                
            else:  # hard
                # 难题：浮沉条件
                question = "一个物体在液体中悬浮，说明什么？"
                answer = "物体密度等于液体密度"
                options = ["物体密度等于液体密度", "物体密度大于液体密度", "物体密度小于液体密度", "无法确定"]
                explanation = "物体悬浮时，F浮=G物，即ρ液gV排=ρ物gV物，所以ρ物=ρ液"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
    
    # 第十一章 功和机械能
    chapter = chapters[4]
    for i in range(15):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_11_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：功的定义
                question = "功的定义是？"
                answer = "力与物体在力的方向上移动距离的乘积"
                options = ["力与物体在力的方向上移动距离的乘积", "力与时间的乘积", "力与速度的乘积", "力与加速度的乘积"]
                explanation = "功W = Fs，其中F是力，s是物体在力的方向上移动的距离"
                
            elif difficulty == 'medium':
                # 中等题：功率
                question = "功率的定义是？"
                answer = "单位时间内做的功"
                options = ["单位时间内做的功", "做的总功", "力与时间的乘积", "功与距离的比值"]
                explanation = "功率P = W/t，表示单位时间内做的功"
                
            else:  # hard
                # 难题：机械能守恒
                question = "在只有重力做功的情况下，机械能守恒的条件是？"
                answer = "只有重力做功"
                options = ["只有重力做功", "有摩擦力做功", "有外力做功", "有空气阻力做功"]
                explanation = "机械能守恒的条件是只有重力（或弹力）做功，其他力不做功"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
    
    # 第十二章 简单机械
    chapter = chapters[5]
    for i in range(15):
        for difficulty in ['easy', 'medium', 'hard']:
            question_id = f"physics_baxia_12_{difficulty}_{i+1:02d}"
            
            if difficulty == 'easy':
                # 简单题：杠杆平衡条件
                question = "杠杆平衡的条件是？"
                answer = "动力×动力臂=阻力×阻力臂"
                options = ["动力×动力臂=阻力×阻力臂", "动力=阻力", "动力臂=阻力臂", "动力+阻力=0"]
                explanation = "杠杆平衡条件：F₁L₁ = F₂L₂，即动力×动力臂=阻力×阻力臂"
                
            elif difficulty == 'medium':
                # 中等题：滑轮组
                question = "使用滑轮组可以省力，但不能省功，这是因为什么？"
                answer = "功的原理"
                options = ["功的原理", "能量守恒", "机械能守恒", "杠杆原理"]
                explanation = "功的原理：使用任何机械都不能省功，只能省力或改变力的方向"
                
            else:  # hard
                # 难题：机械效率
                question = "机械效率的定义是？"
                answer = "有用功与总功的比值"
                options = ["有用功与总功的比值", "总功与有用功的比值", "有用功与额外功的比值", "额外功与有用功的比值"]
                explanation = "机械效率η = W有用/W总，表示有用功占总功的百分比"
            
            questions_data.append({
                'question_id': question_id,
                'subject': '物理',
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
            f"八下物理{q['chapter'].split('·')[1]}知识点", 
            f"{q['difficulty']}难度题目，注意理解物理概念"
        ))
    
    conn.commit()
    conn.close()
    print(f"✅ 成功插入 {len(questions_data)} 道八下物理题目")

if __name__ == "__main__":
    generate_physics_questions()
