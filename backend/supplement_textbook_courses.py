#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
补充教材同步课程
为练习题表中的教材章节创建对应的课程
"""

import sqlite3
import json
from datetime import datetime

def supplement_textbook_courses():
    """补充教材同步课程"""
    conn = sqlite3.connect('data/enhanced_ai_study.db')
    cursor = conn.cursor()
    
    print("🔄 开始补充教材同步课程...")
    
    # 获取练习题表中的所有教材章节
    cursor.execute("""
        SELECT DISTINCT subject, grade_level, chapter 
        FROM questions 
        WHERE chapter NOT LIKE '%·%' 
        AND chapter IN ('第十一章 三角形', '第十二章 全等三角形', '第十三章 轴对称', 
                        '第十四章 整式的乘法与因式分解', '第十五章 分式', 
                        '第十六章 二次根式', '第十七章 勾股定理', '第十八章 平行四边形', 
                        '第十九章 一次函数', '第二十章 数据的分析')
        ORDER BY subject, grade_level, chapter
    """)
    
    chapters = cursor.fetchall()
    print(f"📚 找到 {len(chapters)} 个教材章节需要补充课程")
    
    # 为每个章节创建课程
    courses_added = 0
    for subject, grade_level, chapter in chapters:
        print(f"  📖 处理 {subject} {grade_level} {chapter}")
        
        # 检查是否已有课程
        cursor.execute("""
            SELECT COUNT(*) FROM courses 
            WHERE subject = ? AND grade_level = ? AND chapter = ? AND is_active = 1
        """, (subject, grade_level, chapter))
        
        if cursor.fetchone()[0] > 0:
            print(f"    ✅ 已有课程，跳过")
            continue
        
        # 创建课程
        course_data = [
            (subject, "初二" if grade_level == "L4" else "初三", 
             grade_level, chapter, "1.1 基础概念", 
             f"学习{chapter}的基础概念和基本方法", 
             f"{chapter}基础,{chapter}概念", "", "medium", 45, 1, 1),
            (subject, "初二" if grade_level == "L4" else "初三", 
             grade_level, chapter, "1.2 应用练习", 
             f"通过练习掌握{chapter}的应用技巧", 
             f"{chapter}应用,{chapter}练习", "", "medium", 45, 1, 1)
        ]
        
        cursor.executemany("""
            INSERT INTO courses (
                subject, grade, grade_level, chapter, section, title, 
                content, knowledge_points, resources, difficulty, duration, is_active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, course_data)
        
        courses_added += len(course_data)
        print(f"    ✅ 添加了 {len(course_data)} 门课程")
    
    conn.commit()
    conn.close()
    
    print(f"🎉 教材同步课程补充完成，共添加 {courses_added} 门课程")

if __name__ == "__main__":
    supplement_textbook_courses()
