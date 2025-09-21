#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单更新courses表
"""

import sqlite3
import os

def update_courses():
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(backend_dir)
    db_path = os.path.join(project_root, "enhanced_ai_study.db")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 清空现有数据
    cursor.execute("DELETE FROM courses")
    
    # 插入数学课程
    math_courses = [
        ("数学", "初二", "L4", "第十一章 三角形", "三角形", "三角形的基本概念和性质", "medium", 45, True, None),
        ("数学", "初二", "L4", "第十二章 全等三角形", "全等三角形", "全等三角形的判定和性质", "medium", 50, True),
        ("数学", "初二", "L4", "第十三章 轴对称", "轴对称", "轴对称图形和等腰三角形", "easy", 40, False),
        ("数学", "初二", "L4", "第十四章 整式的乘法与因式分解", "整式运算", "整式乘法和因式分解", "hard", 55, True),
        ("数学", "初二", "L4", "第十五章 分式", "分式", "分式的运算和方程", "medium", 50, True),
        ("数学", "初二", "L5", "第十六章 二次根式", "二次根式", "二次根式的运算", "medium", 45, True),
        ("数学", "初二", "L5", "第十七章 勾股定理", "勾股定理", "勾股定理及其应用", "hard", 50, True),
        ("数学", "初二", "L5", "第十八章 平行四边形", "平行四边形", "平行四边形的性质和判定", "medium", 45, True),
        ("数学", "初二", "L5", "第十九章 一次函数", "一次函数", "一次函数的图像和性质", "hard", 50, True),
        ("数学", "初二", "L5", "第二十章 数据的分析", "数据分析", "统计和概率", "easy", 40, False),
    ]
    
    for course in math_courses:
        cursor.execute("""
            INSERT INTO courses (subject, grade, grade_level, chapter, section, 
                               title, content, difficulty, duration, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, course)
    
    # 插入物理课程
    physics_courses = [
        ("物理", "初二", "L4", "第一章 机械运动", "机械运动", "匀速直线运动和变速运动", "medium", 45, True),
        ("物理", "初二", "L4", "第二章 声现象", "声现象", "声音的产生、传播和特征", "easy", 40, True),
        ("物理", "初二", "L4", "第三章 物态变化", "物态变化", "固体、液体、气体的相互转化", "medium", 45, True),
        ("物理", "初二", "L4", "第四章 光现象", "光现象", "光的直线传播、反射和折射", "hard", 50, True),
        ("物理", "初二", "L4", "第五章 透镜及其应用", "透镜", "凸透镜和凹透镜的成像规律", "hard", 50, True),
        ("物理", "初二", "L4", "第六章 质量与密度", "质量密度", "质量和密度的概念及计算", "medium", 45, True),
        ("物理", "初二", "L5", "第七章 力", "力", "力的概念、测量和力的三要素", "medium", 45, True),
        ("物理", "初二", "L5", "第八章 运动和力", "运动和力", "牛顿第一定律和摩擦力", "hard", 50, True),
        ("物理", "初二", "L5", "第九章 压强", "压强", "压强的概念和液体压强", "hard", 50, True),
        ("物理", "初二", "L5", "第十章 浮力", "浮力", "浮力的概念和阿基米德原理", "hard", 50, True),
        ("物理", "初二", "L5", "第十一章 功和机械能", "功和能", "功的概念和机械能守恒", "medium", 45, True),
        ("物理", "初二", "L5", "第十二章 简单机械", "简单机械", "杠杆、滑轮和机械效率", "medium", 45, True),
    ]
    
    for course in physics_courses:
        cursor.execute("""
            INSERT INTO courses (subject, grade, grade_level, chapter, section, 
                               title, content, difficulty, duration, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, course)
    
    # 插入其他学科课程
    other_courses = [
        ("化学", "初三", "L4", "第一单元 走进化学世界", "化学入门", "化学的基本概念和实验", "easy", 40, True),
        ("化学", "初三", "L4", "第二单元 我们周围的空气", "空气", "空气的组成和氧气", "medium", 45, True),
        ("化学", "初三", "L4", "第三单元 物质构成的奥秘", "物质构成", "原子、分子和离子", "hard", 50, True),
        ("化学", "初三", "L4", "第四单元 自然界的水", "水", "水的组成和净化", "medium", 45, True),
        ("化学", "初三", "L4", "第五单元 化学方程式", "化学方程式", "化学方程式的书写和配平", "hard", 55, True),
        ("化学", "初三", "L4", "第六单元 碳和碳的氧化物", "碳的化合物", "碳单质和二氧化碳", "medium", 45, True),
        ("化学", "初三", "L4", "第七单元 燃料及其利用", "燃料", "燃烧和燃料的利用", "easy", 40, False),
        
        ("英语", "初二", "L4", "Unit 1 Where did you go on vacation?", "假期活动", "过去时态和假期话题", "medium", 40, True),
        ("英语", "初二", "L4", "Unit 2 How often do you exercise?", "运动频率", "频率副词和运动话题", "easy", 40, True),
        ("英语", "初二", "L4", "Unit 3 I'm more outgoing than my sister.", "比较级", "形容词比较级和人物描述", "medium", 40, True),
        ("英语", "初二", "L4", "Unit 4 What's the best movie theater?", "最高级", "形容词最高级和娱乐话题", "medium", 40, True),
        ("英语", "初二", "L4", "Unit 5 Do you want to watch a game show?", "电视节目", "want to do结构和娱乐话题", "easy", 40, True),
        ("英语", "初二", "L5", "Unit 1 What's the matter?", "健康问题", "身体部位和健康话题", "medium", 40, True),
        ("英语", "初二", "L5", "Unit 2 I'll help to clean up the city parks.", "志愿服务", "will结构和环保话题", "medium", 40, True),
        ("英语", "初二", "L5", "Unit 3 Could you please clean your room?", "请求", "could you please结构和家务话题", "easy", 40, True),
        ("英语", "初二", "L5", "Unit 4 Why don't you talk to your parents?", "建议", "why don't you结构和家庭话题", "medium", 40, True),
        ("英语", "初二", "L5", "Unit 5 What were you doing when the rainstorm came?", "过去进行时", "过去进行时和天气话题", "hard", 45, True),
        
        ("语文", "初二", "L4", "第一单元 新闻阅读", "新闻阅读", "新闻的特点和阅读方法", "medium", 40, True),
        ("语文", "初二", "L4", "第二单元 回忆性散文", "回忆散文", "散文的写作特点和情感表达", "medium", 40, True),
        ("语文", "初二", "L4", "第三单元 山水游记", "山水游记", "游记的写作方法和景物描写", "medium", 40, True),
        ("语文", "初二", "L4", "第四单元 散文", "散文", "散文的文体特点和写作技巧", "medium", 40, True),
        ("语文", "初二", "L4", "第五单元 说明文", "说明文", "说明文的特点和说明方法", "easy", 40, True),
        ("语文", "初二", "L4", "第六单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        ("语文", "初二", "L5", "第一单元 民俗风情", "民俗风情", "民俗文化的了解和写作", "medium", 40, True),
        ("语文", "初二", "L5", "第二单元 科技说明文", "科技说明文", "科技说明文的阅读和写作", "medium", 40, True),
        ("语文", "初二", "L5", "第三单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        ("语文", "初二", "L5", "第四单元 演讲词", "演讲词", "演讲词的写作和表达技巧", "medium", 40, True),
        ("语文", "初二", "L5", "第五单元 游记", "游记", "游记的写作方法和技巧", "medium", 40, True),
        ("语文", "初二", "L5", "第六单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        
        ("生物", "初二", "L4", "第五单元 生物圈中的其他生物", "其他生物", "动物、植物和微生物", "medium", 45, True),
        ("生物", "初二", "L4", "第六单元 生物的多样性及其保护", "生物多样性", "生物多样性的保护和生态平衡", "medium", 40, True),
        ("生物", "初二", "L5", "第七单元 生物圈中生命的延续和发展", "生命延续", "生殖、发育和遗传", "hard", 50, True),
        ("生物", "初二", "L5", "第八单元 健康地生活", "健康生活", "健康的生活方式 and 疾病预防", "easy", 40, True),
    ]
    
    for course in other_courses:
        cursor.execute("""
            INSERT INTO courses (subject, grade, grade_level, chapter, section, 
                               title, content, difficulty, duration, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, course)
    
    conn.commit()
    conn.close()
    
    print("✅ 所有学科courses表更新完成！")
    print(f"共插入 {len(math_courses) + len(physics_courses) + len(other_courses)} 个课程")

if __name__ == "__main__":
    update_courses()
