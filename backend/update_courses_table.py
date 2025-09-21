#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新courses表，添加标准教材章节
"""

import sqlite3
import os
from datetime import datetime

def update_courses_table():
    """更新courses表，添加标准教材章节"""
    
    # 统一数据库路径
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(backend_dir)
    db_path = os.path.join(project_root, 'enhanced_ai_study.db')
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 先删除旧的数学课程数据
    cursor.execute("DELETE FROM courses WHERE subject='数学' AND grade_level='L4'")
    print("✅ 已清理旧的数学课程数据")
    
    # 标准教材章节数据
    math_courses = [
        # 八年级上册
        {
            "course_id": 101,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十一章 三角形",
            "section": "11.1",
            "title": "11.1 与三角形有关的线段",
            "description": "学习三角形三边关系、三角形的高、中线、角平分线等基本概念",
            "content": "掌握三角形三边关系定理，理解三角形的高、中线、角平分线的定义和性质",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 102,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十一章 三角形",
            "section": "11.2",
            "title": "11.2 与三角形有关的角",
            "description": "学习三角形内角和定理、外角定理等",
            "content": "掌握三角形内角和为180°，理解外角定理及其应用",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 103,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十二章 全等三角形",
            "section": "12.1",
            "title": "12.1 全等三角形",
            "description": "学习全等三角形的概念和性质",
            "content": "理解全等三角形的定义，掌握全等三角形的性质",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 104,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十二章 全等三角形",
            "section": "12.2",
            "title": "12.2 三角形全等的判定",
            "description": "学习三角形全等的判定方法",
            "content": "掌握SSS、SAS、ASA、AAS、HL等全等判定方法",
            "difficulty": "hard",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 105,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十三章 轴对称",
            "section": "13.1",
            "title": "13.1 轴对称",
            "description": "学习轴对称图形的概念和性质",
            "content": "理解轴对称图形的定义，掌握轴对称的性质",
            "difficulty": "easy",
            "duration": 40,
            "is_active": 1
        },
        {
            "course_id": 106,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十四章 整式的乘法与因式分解",
            "section": "14.1",
            "title": "14.1 整式的乘法",
            "description": "学习整式乘法的运算法则",
            "content": "掌握同底数幂相乘、幂的乘方、积的乘方等运算法则",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 107,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十四章 整式的乘法与因式分解",
            "section": "14.2",
            "title": "14.2 乘法公式",
            "description": "学习平方差公式和完全平方公式",
            "content": "掌握(a+b)(a-b)=a²-b²和(a±b)²=a²±2ab+b²公式",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 108,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十五章 分式",
            "section": "15.1",
            "title": "15.1 分式",
            "description": "学习分式的概念和基本性质",
            "content": "理解分式的定义，掌握分式的基本性质",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 109,
            "subject": "数学",
            "grade": "八年级上学期",
            "grade_level": "L4",
            "chapter": "第十五章 分式",
            "section": "15.2",
            "title": "15.2 分式的运算",
            "description": "学习分式的加减乘除运算",
            "content": "掌握分式的四则运算法则",
            "difficulty": "hard",
            "duration": 45,
            "is_active": 1
        },
        
        # 八年级下册
        {
            "course_id": 201,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十六章 二次根式",
            "section": "16.1",
            "title": "16.1 二次根式",
            "description": "学习二次根式的概念和性质",
            "content": "理解二次根式的定义，掌握二次根式的基本性质",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 202,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十六章 二次根式",
            "section": "16.2",
            "title": "16.2 二次根式的乘除",
            "description": "学习二次根式的乘除运算",
            "content": "掌握二次根式的乘除运算法则",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 203,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十七章 勾股定理",
            "section": "17.1",
            "title": "17.1 勾股定理",
            "description": "学习勾股定理及其证明",
            "content": "掌握勾股定理：直角三角形两直角边的平方和等于斜边的平方",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 204,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十七章 勾股定理",
            "section": "17.2",
            "title": "17.2 勾股定理的逆定理",
            "description": "学习勾股定理的逆定理及其应用",
            "content": "掌握勾股定理的逆定理及其在实际问题中的应用",
            "difficulty": "hard",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 205,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十八章 平行四边形",
            "section": "18.1",
            "title": "18.1 平行四边形",
            "description": "学习平行四边形的性质和判定",
            "content": "掌握平行四边形的性质和判定方法",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 206,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十八章 平行四边形",
            "section": "18.2",
            "title": "18.2 特殊的平行四边形",
            "description": "学习矩形、菱形、正方形的性质和判定",
            "content": "掌握矩形、菱形、正方形的性质和判定方法",
            "difficulty": "hard",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 207,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十九章 一次函数",
            "section": "19.1",
            "title": "19.1 函数",
            "description": "学习函数的概念和表示方法",
            "content": "理解函数的概念，掌握函数的表示方法",
            "difficulty": "medium",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 208,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第十九章 一次函数",
            "section": "19.2",
            "title": "19.2 一次函数",
            "description": "学习一次函数的概念、图像和性质",
            "content": "掌握一次函数的概念、图像和性质",
            "difficulty": "hard",
            "duration": 45,
            "is_active": 1
        },
        {
            "course_id": 209,
            "subject": "数学",
            "grade": "八年级下学期",
            "grade_level": "L4",
            "chapter": "第二十章 数据的分析",
            "section": "20.1",
            "title": "20.1 数据的集中趋势",
            "description": "学习平均数、中位数、众数等统计量",
            "content": "掌握平均数、中位数、众数的概念和计算方法",
            "difficulty": "easy",
            "duration": 40,
            "is_active": 1
        }
    ]
    
    # 插入新的课程数据
    for course in math_courses:
        cursor.execute("""
            INSERT INTO courses (
                course_id, subject, grade, grade_level, chapter, section, 
                title, content, difficulty, duration, is_active,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            course["course_id"], course["subject"], course["grade"], 
            course["grade_level"], course["chapter"], course["section"],
            course["title"], course["content"], course["difficulty"], 
            course["duration"], course["is_active"], datetime.now(), datetime.now()
        ))
    
    conn.commit()
    conn.close()
    
    print(f"✅ 成功添加 {len(math_courses)} 个数学课程")
    print("📚 包含章节：")
    for course in math_courses:
        print(f"  - {course['chapter']} {course['title']}")

if __name__ == "__main__":
    update_courses_table()
