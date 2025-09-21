#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新所有学科的courses表数据
"""

import sqlite3
import os

def update_all_subjects_courses():
    """更新所有学科的courses表"""
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(backend_dir)
    db_path = os.path.join(project_root, "enhanced_ai_study.db")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 清空现有数据
    cursor.execute("DELETE FROM courses")
    
    # 各学科课程数据
    courses_data = [
        # 数学
        ("math_11", "数学", "初二", "L4", "第十一章 三角形", "三角形", "三角形的基本概念和性质", "medium", 45, True),
        ("math_12", "数学", "初二", "L4", "第十二章 全等三角形", "全等三角形", "全等三角形的判定和性质", "medium", 50, True),
        ("math_13", "数学", "初二", "L4", "第十三章 轴对称", "轴对称", "轴对称图形和等腰三角形", "easy", 40, False),
        ("math_14", "数学", "初二", "L4", "第十四章 整式的乘法与因式分解", "整式运算", "整式乘法和因式分解", "hard", 55, True),
        ("math_15", "数学", "初二", "L4", "第十五章 分式", "分式", "分式的运算和方程", "medium", 50, True),
        ("math_16", "数学", "初二", "L5", "第十六章 二次根式", "二次根式", "二次根式的运算", "medium", 45, True),
        ("math_17", "数学", "初二", "L5", "第十七章 勾股定理", "勾股定理", "勾股定理及其应用", "hard", 50, True),
        ("math_18", "数学", "初二", "L5", "第十八章 平行四边形", "平行四边形", "平行四边形的性质和判定", "medium", 45, True),
        ("math_19", "数学", "初二", "L5", "第十九章 一次函数", "一次函数", "一次函数的图像和性质", "hard", 50, True),
        ("math_20", "数学", "初二", "L5", "第二十章 数据的分析", "数据分析", "统计和概率", "easy", 40, False),
        
        # 物理
        ("physics_1", "物理", "初二", "L4", "第一章 机械运动", "机械运动", "匀速直线运动和变速运动", "medium", 45, True),
        ("physics_2", "物理", "初二", "L4", "第二章 声现象", "声现象", "声音的产生、传播和特征", "easy", 40, True),
        ("physics_3", "物理", "初二", "L4", "第三章 物态变化", "物态变化", "固体、液体、气体的相互转化", "medium", 45, True),
        ("physics_4", "物理", "初二", "L4", "第四章 光现象", "光现象", "光的直线传播、反射和折射", "hard", 50, True),
        ("physics_5", "物理", "初二", "L4", "第五章 透镜及其应用", "透镜", "凸透镜和凹透镜的成像规律", "hard", 50, True),
        ("physics_6", "物理", "初二", "L4", "第六章 质量与密度", "质量密度", "质量和密度的概念及计算", "medium", 45, True),
        ("physics_7", "物理", "初二", "L5", "第七章 力", "力", "力的概念、测量和力的三要素", "medium", 45, True),
        ("physics_8", "物理", "初二", "L5", "第八章 运动和力", "运动和力", "牛顿第一定律和摩擦力", "hard", 50, True),
        ("physics_9", "物理", "初二", "L5", "第九章 压强", "压强", "压强的概念和液体压强", "hard", 50, True),
        ("physics_10", "物理", "初二", "L5", "第十章 浮力", "浮力", "浮力的概念和阿基米德原理", "hard", 50, True),
        ("physics_11", "物理", "初二", "L5", "第十一章 功和机械能", "功和能", "功的概念和机械能守恒", "medium", 45, True),
        ("physics_12", "物理", "初二", "L5", "第十二章 简单机械", "简单机械", "杠杆、滑轮和机械效率", "medium", 45, True),
        
        # 化学
        ("chemistry_1", "化学", "初三", "L4", "第一单元 走进化学世界", "化学入门", "化学的基本概念和实验", "easy", 40, True),
        ("chemistry_2", "化学", "初三", "L4", "第二单元 我们周围的空气", "空气", "空气的组成和氧气", "medium", 45, True),
        ("chemistry_3", "化学", "初三", "L4", "第三单元 物质构成的奥秘", "物质构成", "原子、分子和离子", "hard", 50, True),
        ("chemistry_4", "化学", "初三", "L4", "第四单元 自然界的水", "水", "水的组成和净化", "medium", 45, True),
        ("chemistry_5", "化学", "初三", "L4", "第五单元 化学方程式", "化学方程式", "化学方程式的书写和配平", "hard", 55, True),
        ("chemistry_6", "化学", "初三", "L4", "第六单元 碳和碳的氧化物", "碳的化合物", "碳单质和二氧化碳", "medium", 45, True),
        ("chemistry_7", "化学", "初三", "L4", "第七单元 燃料及其利用", "燃料", "燃烧和燃料的利用", "easy", 40, False),
        
        # 英语
        ("english_1", "英语", "初二", "L4", "Unit 1 Where did you go on vacation?", "假期活动", "过去时态和假期话题", "medium", 40, True),
        ("english_2", "英语", "初二", "L4", "Unit 2 How often do you exercise?", "运动频率", "频率副词和运动话题", "easy", 40, True),
        ("english_3", "英语", "初二", "L4", "Unit 3 I'm more outgoing than my sister.", "比较级", "形容词比较级和人物描述", "medium", 40, True),
        ("english_4", "英语", "初二", "L4", "Unit 4 What's the best movie theater?", "最高级", "形容词最高级和娱乐话题", "medium", 40, True),
        ("english_5", "英语", "初二", "L4", "Unit 5 Do you want to watch a game show?", "电视节目", "want to do结构和娱乐话题", "easy", 40, True),
        ("english_6", "英语", "初二", "L4", "Unit 6 I'm going to study computer science.", "将来时", "be going to结构和职业话题", "medium", 40, True),
        ("english_7", "英语", "初二", "L4", "Unit 7 Will people have robots?", "一般将来时", "will结构和科技话题", "medium", 40, True),
        ("english_8", "英语", "初二", "L4", "Unit 8 How do you make a banana milk shake?", "制作过程", "祈使句和食物话题", "easy", 40, True),
        ("english_9", "英语", "初二", "L4", "Unit 9 Can you come to my party?", "邀请", "can/could结构和社交话题", "easy", 40, True),
        ("english_10", "英语", "初二", "L4", "Unit 10 If you go to the party, you'll have a great time!", "条件句", "if条件句和假设话题", "hard", 45, True),
        ("english_11", "英语", "初二", "L5", "Unit 1 What's the matter?", "健康问题", "身体部位和健康话题", "medium", 40, True),
        ("english_12", "英语", "初二", "L5", "Unit 2 I'll help to clean up the city parks.", "志愿服务", "will结构和环保话题", "medium", 40, True),
        ("english_13", "英语", "初二", "L5", "Unit 3 Could you please clean your room?", "请求", "could you please结构和家务话题", "easy", 40, True),
        ("english_14", "英语", "初二", "L5", "Unit 4 Why don't you talk to your parents?", "建议", "why don't you结构和家庭话题", "medium", 40, True),
        ("english_15", "英语", "初二", "L5", "Unit 5 What were you doing when the rainstorm came?", "过去进行时", "过去进行时和天气话题", "hard", 45, True),
        ("english_16", "英语", "初二", "L5", "Unit 6 An old man tried to move the mountains.", "故事", "过去时和神话故事", "medium", 40, True),
        ("english_17", "英语", "初二", "L5", "Unit 7 What's the highest mountain in the world?", "地理", "最高级和地理话题", "medium", 40, True),
        ("english_18", "英语", "初二", "L5", "Unit 8 Have you read Treasure Island yet?", "现在完成时", "现在完成时和阅读话题", "hard", 45, True),
        ("english_19", "英语", "初二", "L5", "Unit 9 Have you ever been to a museum?", "经历", "现在完成时和经历话题", "medium", 40, True),
        ("english_20", "英语", "初二", "L5", "Unit 10 I've had this bike for three years.", "拥有", "现在完成时和拥有话题", "medium", 40, True),
        
        # 语文
        ("chinese_1", "语文", "初二", "L4", "第一单元 新闻阅读", "新闻阅读", "新闻的特点和阅读方法", "medium", 40, True),
        ("chinese_2", "语文", "初二", "L4", "第二单元 回忆性散文", "回忆散文", "散文的写作特点和情感表达", "medium", 40, True),
        ("chinese_3", "语文", "初二", "L4", "第三单元 山水游记", "山水游记", "游记的写作方法和景物描写", "medium", 40, True),
        ("chinese_4", "语文", "初二", "L4", "第四单元 散文", "散文", "散文的文体特点和写作技巧", "medium", 40, True),
        ("chinese_5", "语文", "初二", "L4", "第五单元 说明文", "说明文", "说明文的特点和说明方法", "easy", 40, True),
        ("chinese_6", "语文", "初二", "L4", "第六单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        ("chinese_7", "语文", "初二", "L5", "第一单元 民俗风情", "民俗风情", "民俗文化的了解和写作", "medium", 40, True),
        ("chinese_8", "语文", "初二", "L5", "第二单元 科技说明文", "科技说明文", "科技说明文的阅读和写作", "medium", 40, True),
        ("chinese_9", "语文", "初二", "L5", "第三单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        ("chinese_10", "语文", "初二", "L5", "第四单元 演讲词", "演讲词", "演讲词的写作和表达技巧", "medium", 40, True),
        ("chinese_11", "语文", "初二", "L5", "第五单元 游记", "游记", "游记的写作方法和技巧", "medium", 40, True),
        ("chinese_12", "语文", "初二", "L5", "第六单元 古诗文", "古诗文", "古诗词的鉴赏和文言文阅读", "hard", 50, True),
        
        # 生物
        ("biology_1", "生物", "初二", "L4", "第五单元 生物圈中的其他生物", "其他生物", "动物、植物和微生物", "medium", 45, True),
        ("biology_2", "生物", "初二", "L4", "第六单元 生物的多样性及其保护", "生物多样性", "生物多样性的保护和生态平衡", "medium", 40, True),
        ("biology_3", "生物", "初二", "L5", "第七单元 生物圈中生命的延续和发展", "生命延续", "生殖、发育和遗传", "hard", 50, True),
        ("biology_4", "生物", "初二", "L5", "第八单元 健康地生活", "健康生活", "健康的生活方式 and 疾病预防", "easy", 40, True),
    ]
    
    # 插入课程数据
    for course in courses_data:
        cursor.execute("""
            INSERT INTO courses (
                subject, grade, grade_level, chapter, section, 
                title, content, difficulty, duration, is_active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, course[1:])
    
    conn.commit()
    conn.close()
    
    print("✅ 所有学科courses表更新完成！")
    print(f"共插入 {len(courses_data)} 个课程")

if __name__ == "__main__":
    update_all_subjects_courses()