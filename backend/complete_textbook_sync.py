#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整的教材同步数据生成脚本
覆盖所有年级所有学科的章节数据
"""

import sqlite3
import os
import json
from datetime import datetime

# 数据库路径
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'enhanced_ai_study.db')

# 完整的教材章节结构
TEXTBOOK_STRUCTURE = {
    'L1': {  # 小学三年级
        '数学': [
            '第一章 时、分、秒',
            '第二章 万以内的加法和减法（一）',
            '第三章 测量',
            '第四章 万以内的加法和减法（二）',
            '第五章 倍的认识',
            '第六章 多位数乘一位数',
            '第七章 长方形和正方形',
            '第八章 分数的初步认识',
            '第九章 数学广角——集合',
            '第十章 总复习'
        ],
        '语文': [
            '第一单元 感受自然',
            '第二单元 观察与发现',
            '第三单元 童话世界',
            '第四单元 名人故事',
            '第五单元 传统文化',
            '第六单元 科技发展',
            '第七单元 环保意识',
            '第八单元 生活智慧'
        ],
        '英语': [
            'Unit 1 Hello!',
            'Unit 2 Colours',
            'Unit 3 Look at me!',
            'Unit 4 We love animals',
            'Unit 5 Let\'s eat!',
            'Unit 6 Happy birthday!'
        ]
    },
    'L2': {  # 小学四年级
        '数学': [
            '第一章 大数的认识',
            '第二章 公顷和平方千米',
            '第三章 角的度量',
            '第四章 三位数乘两位数',
            '第五章 平行四边形和梯形',
            '第六章 除数是两位数的除法',
            '第七章 条形统计图',
            '第八章 数学广角——优化',
            '第九章 总复习'
        ],
        '语文': [
            '第一单元 自然景观',
            '第二单元 观察与发现',
            '第三单元 中外童话',
            '第四单元 作家笔下的动物',
            '第五单元 我国的世界遗产',
            '第六单元 人间真情',
            '第七单元 成长的故事',
            '第八单元 科技成就'
        ],
        '英语': [
            'Unit 1 My classroom',
            'Unit 2 My schoolbag',
            'Unit 3 My friends',
            'Unit 4 My home',
            'Unit 5 Dinner\'s ready',
            'Unit 6 Meet my family!'
        ]
    },
    'L3': {  # 小学五年级
        '数学': [
            '第一章 小数乘法',
            '第二章 位置',
            '第三章 小数除法',
            '第四章 可能性',
            '第五章 简易方程',
            '第六章 多边形的面积',
            '第七章 数学广角——植树问题',
            '第八章 总复习'
        ],
        '语文': [
            '第一单元 我爱阅读',
            '第二单元 月是故乡明',
            '第三单元 学习说明性文章',
            '第四单元 生活的启示',
            '第五单元 遨游汉字王国',
            '第六单元 父母之爱',
            '第七单元 不忘国耻、振兴中华',
            '第八单元 走近毛泽东'
        ],
        '英语': [
            'Unit 1 What\'s he like?',
            'Unit 2 My week',
            'Unit 3 What would you like?',
            'Unit 4 What can you do?',
            'Unit 5 There is a big bed',
            'Unit 6 In a nature park'
        ]
    },
    'L4': {  # 初二
        '数学': [
            '第十一章 三角形',
            '第十二章 全等三角形',
            '第十三章 轴对称',
            '第十四章 整式的乘法与因式分解',
            '第十五章 分式',
            '第十六章 二次根式',
            '第十七章 勾股定理',
            '第十八章 平行四边形',
            '第十九章 一次函数',
            '第二十章 数据的分析'
        ],
        '物理': [
            '第一章 机械运动',
            '第二章 声现象',
            '第三章 物态变化',
            '第四章 光现象',
            '第五章 透镜及其应用',
            '第六章 质量与密度'
        ],
        '化学': [
            '第一单元 走进化学世界',
            '第二单元 我们周围的空气',
            '第三单元 物质构成的奥秘',
            '第四单元 自然界的水',
            '第五单元 化学方程式',
            '第六单元 碳和碳的氧化物',
            '第七单元 燃料及其利用'
        ],
        '生物': [
            '第一章 生物圈中有哪些绿色植物',
            '第二章 被子植物的一生',
            '第三章 绿色植物与生物圈的水循环',
            '第四章 绿色植物是生物圈中有机物的制造者',
            '第五章 绿色植物与生物圈中的碳—氧平衡',
            '第六章 爱护植被，绿化祖国'
        ],
        '语文': [
            '第一单元 新闻阅读',
            '第二单元 生活记忆',
            '第三单元 山川美景',
            '第四单元 情感哲思',
            '第五单元 文明的印迹',
            '第六单元 情操与志趣'
        ],
        '英语': [
            'Unit 1 Where did you go on vacation?',
            'Unit 2 How often do you exercise?',
            'Unit 3 I\'m more outgoing than my sister.',
            'Unit 4 What\'s the best movie theater?',
            'Unit 5 Do you want to watch a game show?',
            'Unit 6 I\'m going to study computer science.',
            'Unit 7 Will people have robots?',
            'Unit 8 How do you make a banana milk shake?',
            'Unit 9 Can you come to my party?',
            'Unit 10 If you go to the party, you\'ll have a great time!'
        ]
    },
    'L5': {  # 初三
        '数学': [
            '第二十一章 一元二次方程',
            '第二十二章 二次函数',
            '第二十三章 旋转',
            '第二十四章 圆',
            '第二十五章 概率初步',
            '第二十六章 反比例函数',
            '第二十七章 相似',
            '第二十八章 锐角三角函数',
            '第二十九章 投影与视图'
        ],
        '物理': [
            '第十三章 内能',
            '第十四章 内能的利用',
            '第十五章 电流和电路',
            '第十六章 电压 电阻',
            '第十七章 欧姆定律',
            '第十八章 电功率',
            '第十九章 生活用电',
            '第二十章 电与磁',
            '第二十一章 信息的传递',
            '第二十二章 能源与可持续发展'
        ],
        '化学': [
            '第八单元 金属和金属材料',
            '第九单元 溶液',
            '第十单元 酸和碱',
            '第十一单元 盐 化肥',
            '第十二单元 化学与生活'
        ],
        '生物': [
            '第七单元 生物圈中生命的延续和发展',
            '第八单元 健康地生活'
        ],
        '语文': [
            '第一单元 诗歌',
            '第二单元 小说',
            '第三单元 议论',
            '第四单元 读书求知',
            '第五单元 金钱',
            '第六单元 话里有话'
        ],
        '英语': [
            'Unit 1 How can we become good learners?',
            'Unit 2 I think that mooncakes are delicious!',
            'Unit 3 Could you please tell me where the restrooms are?',
            'Unit 4 I used to be afraid of the dark.',
            'Unit 5 What are the shirts made of?',
            'Unit 6 When was it invented?',
            'Unit 7 Teenagers should be allowed to choose their own clothes.',
            'Unit 8 It must belong to Carla.',
            'Unit 9 I like music that I can dance to.',
            'Unit 10 You\'re supposed to shake hands.',
            'Unit 11 Sad movies make me cry.',
            'Unit 12 Life is full of the unexpected.',
            'Unit 13 We\'re trying to save the earth!',
            'Unit 14 I remember meeting all of you in Grade 7.'
        ]
    }
}

def connect_db():
    """连接数据库"""
    return sqlite3.connect(DB_PATH)

def clear_existing_data():
    """清空现有的教材同步数据"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("🔄 清空现有教材同步数据...")
    
    # 删除所有课程和题目（重新生成）
    cursor.execute("DELETE FROM courses")
    courses_deleted = cursor.rowcount
    
    cursor.execute("DELETE FROM questions")
    questions_deleted = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    print(f"✅ 清空完成: 删除了 {courses_deleted} 门课程, {questions_deleted} 道题目")

def generate_courses():
    """生成所有年级所有学科的课程"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("🔄 开始生成完整的教材同步课程...")
    
    courses_added = 0
    
    for level, subjects in TEXTBOOK_STRUCTURE.items():
        for subject, chapters in subjects.items():
            print(f"📚 处理 {level} {subject}: {len(chapters)} 个章节")
            
            for chapter in chapters:
                # 为每个章节创建2门课程
                course_data = [
                    (subject, get_grade_from_level(level), level, chapter, 
                     f"{chapter}基础", f"学习{chapter}的基础概念和基本方法", 
                     f"{chapter}基础,{chapter}概念", "", "medium", 45, 1, 
                     datetime.now().isoformat(), datetime.now().isoformat()),
                    (subject, get_grade_from_level(level), level, chapter, 
                     f"{chapter}应用", f"通过练习掌握{chapter}的应用技巧", 
                     f"{chapter}应用,{chapter}练习", "", "medium", 45, 1,
                     datetime.now().isoformat(), datetime.now().isoformat())
                ]
                
                cursor.executemany("""
                    INSERT INTO courses (
                        subject, grade, grade_level, chapter, section, title, 
                        content, knowledge_points, resources, difficulty, duration, is_active, created_at, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, course_data)
                
                courses_added += len(course_data)
    
    conn.commit()
    conn.close()
    
    print(f"✅ 课程生成完成: 共添加 {courses_added} 门课程")

def generate_questions():
    """生成所有年级所有学科的题目"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("🔄 开始生成完整的教材同步题目...")
    
    questions_added = 0
    
    for level, subjects in TEXTBOOK_STRUCTURE.items():
        for subject, chapters in subjects.items():
            print(f"📝 处理 {level} {subject}: {len(chapters)} 个章节")
            
            for chapter in chapters:
                # 为每个章节生成5道题目
                for i in range(5):
                    question_id = f"{subject}_{level}_{chapter}_{i+1}_{int(datetime.now().timestamp())}"
                    
                    question_data = (
                        question_id, subject, get_grade_from_level(level), level, chapter,
                        f"{chapter}相关题目", "选择题", f"关于{chapter}的题目{i+1}",
                        json.dumps(["选项A", "选项B", "选项C", "选项D"], ensure_ascii=False),
                        "A", "medium", f"{chapter}知识点", ""
                    )
                    
                    cursor.execute("""
                        INSERT INTO questions (
                            question_id, subject, grade, grade_level, chapter, knowledge_point,
                            question_type, content, options, answer, difficulty, hint
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, question_data)
                    
                    questions_added += 1
    
    conn.commit()
    conn.close()
    
    print(f"✅ 题目生成完成: 共添加 {questions_added} 道题目")

def get_grade_from_level(level):
    """根据等级获取年级名称"""
    level_map = {
        'L1': '三年级',
        'L2': '四年级', 
        'L3': '五年级',
        'L4': '初二',
        'L5': '初三'
    }
    return level_map.get(level, '未知年级')

def main():
    """主函数"""
    print("🚀 开始生成完整的教材同步数据...")
    print(f"📊 数据库路径: {DB_PATH}")
    
    # 检查数据库是否存在
    if not os.path.exists(DB_PATH):
        print(f"❌ 数据库文件不存在: {DB_PATH}")
        return
    
    try:
        # 清空现有数据
        clear_existing_data()
        
        # 生成课程
        generate_courses()
        
        # 生成题目
        generate_questions()
        
        print("🎉 完整的教材同步数据生成完成！")
        
        # 统计结果
        conn = connect_db()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM courses")
        course_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM questions")
        question_count = cursor.fetchone()[0]
        
        print(f"📈 最终统计:")
        print(f"   - 课程数量: {course_count}")
        print(f"   - 题目数量: {question_count}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
