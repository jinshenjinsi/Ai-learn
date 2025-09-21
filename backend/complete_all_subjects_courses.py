#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全面生成所有年级、所有学科的课程数据
"""

import sqlite3
import os
from datetime import datetime

# 数据库路径
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'enhanced_ai_study.db')

# 年级和学科配置
GRADE_CONFIGS = {
    'L1': {'grade': '初一', 'subjects': ['数学', '语文', '英语', '生物', '地理', '历史', '政治']},
    'L2': {'grade': '初二', 'subjects': ['数学', '语文', '英语', '物理', '生物', '地理', '历史', '政治']},
    'L3': {'grade': '初三', 'subjects': ['数学', '语文', '英语', '物理', '化学', '生物', '地理', '历史', '政治']},
    'L4': {'grade': '初二', 'subjects': ['数学', '语文', '英语', '物理', '化学', '生物', '地理', '历史', '政治']},
    'L5': {'grade': '初三', 'subjects': ['数学', '语文', '英语', '物理', '化学', '生物', '地理', '历史', '政治']}
}

# 各学科章节配置
SUBJECT_CHAPTERS = {
    '数学': {
        'L1': ['第一章 有理数', '第二章 整式的加减', '第三章 一元一次方程', '第四章 几何图形初步', '第五章 相交线与平行线', '第六章 实数', '第七章 平面直角坐标系', '第八章 二元一次方程组', '第九章 不等式与不等式组', '第十章 数据的收集、整理与描述'],
        'L2': ['第十一章 三角形', '第十二章 全等三角形', '第十三章 轴对称', '第十四章 整式的乘法与因式分解', '第十五章 分式', '第十六章 二次根式', '第十七章 勾股定理', '第十八章 平行四边形', '第十九章 一次函数', '第二十章 数据的分析'],
        'L3': ['第二十一章 一元二次方程', '第二十二章 二次函数', '第二十三章 旋转', '第二十四章 圆', '第二十五章 概率初步', '第二十六章 反比例函数', '第二十七章 相似', '第二十八章 锐角三角函数', '第二十九章 投影与视图'],
        'L4': ['第十一章 三角形', '第十二章 全等三角形', '第十三章 轴对称', '第十四章 整式的乘法与因式分解', '第十五章 分式', '第十六章 二次根式', '第十七章 勾股定理', '第十八章 平行四边形', '第十九章 一次函数', '第二十章 数据的分析'],
        'L5': ['第二十一章 一元二次方程', '第二十二章 二次函数', '第二十三章 旋转', '第二十四章 圆', '第二十五章 概率初步', '第二十六章 反比例函数', '第二十七章 相似', '第二十八章 锐角三角函数', '第二十九章 投影与视图']
    },
    '语文': {
        'L1': ['第一单元 春', '第二单元 济南的冬天', '第三单元 雨的四季', '第四单元 古代诗歌四首', '第五单元 秋天的怀念', '第六单元 散步', '第七单元 金色花', '第八单元 荷叶·母亲'],
        'L2': ['第一单元 社戏', '第二单元 回延安', '第三单元 安塞腰鼓', '第四单元 灯笼', '第五单元 大自然的语言', '第六单元 阿西莫夫短文两篇', '第七单元 大雁归来', '第八单元 时间的脚印'],
        'L3': ['第一单元 祖国啊，我亲爱的祖国', '第二单元 梅岭三章', '第三单元 短诗五首', '第四单元 海燕', '第五单元 孔乙己', '第六单元 变色龙', '第七单元 蒲柳人家', '第八单元 溜索'],
        'L4': ['第一单元 社戏', '第二单元 回延安', '第三单元 安塞腰鼓', '第四单元 灯笼', '第五单元 大自然的语言', '第六单元 阿西莫夫短文两篇', '第七单元 大雁归来', '第八单元 时间的脚印'],
        'L5': ['第一单元 祖国啊，我亲爱的祖国', '第二单元 梅岭三章', '第三单元 短诗五首', '第四单元 海燕', '第五单元 孔乙己', '第六单元 变色龙', '第七单元 蒲柳人家', '第八单元 溜索']
    },
    '英语': {
        'L1': ['Unit 1 My name\'s Gina', 'Unit 2 This is my sister', 'Unit 3 Is this your pencil?', 'Unit 4 Where\'s my schoolbag?', 'Unit 5 Do you have a soccer ball?', 'Unit 6 Do you like bananas?', 'Unit 7 How much are these socks?', 'Unit 8 When is your birthday?'],
        'L2': ['Unit 1 What\'s the matter?', 'Unit 2 I\'ll help to clean up the city parks', 'Unit 3 Could you please clean your room?', 'Unit 4 Why don\'t you talk to your parents?', 'Unit 5 What were you doing when the rainstorm came?', 'Unit 6 An old man tried to move the mountains', 'Unit 7 What\'s the highest mountain in the world?', 'Unit 8 Have you read Treasure Island yet?'],
        'L3': ['Unit 1 How can we become good learners?', 'Unit 2 I think that mooncakes are delicious!', 'Unit 3 Could you please tell me where the restrooms are?', 'Unit 4 I used to be afraid of the dark', 'Unit 5 What are the shirts made of?', 'Unit 6 When was it invented?', 'Unit 7 Teenagers should be allowed to choose their own clothes', 'Unit 8 It must belong to Carla'],
        'L4': ['Unit 1 What\'s the matter?', 'Unit 2 I\'ll help to clean up the city parks', 'Unit 3 Could you please clean your room?', 'Unit 4 Why don\'t you talk to your parents?', 'Unit 5 What were you doing when the rainstorm came?', 'Unit 6 An old man tried to move the mountains', 'Unit 7 What\'s the highest mountain in the world?', 'Unit 8 Have you read Treasure Island yet?'],
        'L5': ['Unit 1 How can we become good learners?', 'Unit 2 I think that mooncakes are delicious!', 'Unit 3 Could you please tell me where the restrooms are?', 'Unit 4 I used to be afraid of the dark', 'Unit 5 What are the shirts made of?', 'Unit 6 When was it invented?', 'Unit 7 Teenagers should be allowed to choose their own clothes', 'Unit 8 It must belong to Carla']
    },
    '物理': {
        'L2': ['第一章 机械运动', '第二章 声现象', '第三章 物态变化', '第四章 光现象', '第五章 透镜及其应用', '第六章 质量与密度', '第七章 力', '第八章 运动和力', '第九章 压强', '第十章 浮力', '第十一章 功和机械能', '第十二章 简单机械'],
        'L3': ['第十三章 热和能', '第十四章 内能的利用', '第十五章 电流和电路', '第十六章 电压 电阻', '第十七章 欧姆定律', '第十八章 电功率', '第十九章 生活用电', '第二十章 电与磁', '第二十一章 信息的传递', '第二十二章 能源与可持续发展'],
        'L4': ['第一章 机械运动', '第二章 声现象', '第三章 物态变化', '第四章 光现象', '第五章 透镜及其应用', '第六章 质量与密度', '第七章 力', '第八章 运动和力', '第九章 压强', '第十章 浮力', '第十一章 功和机械能', '第十二章 简单机械'],
        'L5': ['第十三章 热和能', '第十四章 内能的利用', '第十五章 电流和电路', '第十六章 电压 电阻', '第十七章 欧姆定律', '第十八章 电功率', '第十九章 生活用电', '第二十章 电与磁', '第二十一章 信息的传递', '第二十二章 能源与可持续发展']
    },
    '化学': {
        'L3': ['第一单元 走进化学世界', '第二单元 我们周围的空气', '第三单元 物质构成的奥秘', '第四单元 自然界的水', '第五单元 化学方程式', '第六单元 碳和碳的氧化物', '第七单元 燃料及其利用', '第八单元 金属和金属材料', '第九单元 溶液', '第十单元 酸和碱', '第十一单元 盐 化肥', '第十二单元 化学与生活'],
        'L4': ['第一单元 走进化学世界', '第二单元 我们周围的空气', '第三单元 物质构成的奥秘', '第四单元 自然界的水', '第五单元 化学方程式', '第六单元 碳和碳的氧化物', '第七单元 燃料及其利用', '第八单元 金属和金属材料', '第九单元 溶液', '第十单元 酸和碱', '第十一单元 盐 化肥', '第十二单元 化学与生活'],
        'L5': ['第一单元 走进化学世界', '第二单元 我们周围的空气', '第三单元 物质构成的奥秘', '第四单元 自然界的水', '第五单元 化学方程式', '第六单元 碳和碳的氧化物', '第七单元 燃料及其利用', '第八单元 金属和金属材料', '第九单元 溶液', '第十单元 酸和碱', '第十一单元 盐 化肥', '第十二单元 化学与生活']
    },
    '生物': {
        'L1': ['第一单元 生物和生物圈', '第二单元 生物体的结构层次', '第三单元 生物圈中的绿色植物', '第四单元 生物圈中的人', '第五单元 生物圈中的其他生物', '第六单元 生物的多样性及其保护'],
        'L2': ['第七单元 生物圈中生命的延续和发展', '第八单元 健康地生活', '第九单元 生物技术', '第十单元 现代生物技术'],
        'L3': ['第七单元 生物圈中生命的延续和发展', '第八单元 健康地生活', '第九单元 生物技术', '第十单元 现代生物技术'],
        'L4': ['第七单元 生物圈中生命的延续和发展', '第八单元 健康地生活', '第九单元 生物技术', '第十单元 现代生物技术'],
        'L5': ['第七单元 生物圈中生命的延续和发展', '第八单元 健康地生活', '第九单元 生物技术', '第十单元 现代生物技术']
    },
    '地理': {
        'L1': ['第一章 地球和地图', '第二章 陆地和海洋', '第三章 天气与气候', '第四章 居民与聚落', '第五章 发展与合作'],
        'L2': ['第六章 我们生活的大洲——亚洲', '第七章 我们邻近的地区和国家', '第八章 东半球其他的地区和国家', '第九章 西半球的国家', '第十章 极地地区'],
        'L3': ['第六章 我们生活的大洲——亚洲', '第七章 我们邻近的地区和国家', '第八章 东半球其他的地区和国家', '第九章 西半球的国家', '第十章 极地地区'],
        'L4': ['第六章 我们生活的大洲——亚洲', '第七章 我们邻近的地区和国家', '第八章 东半球其他的地区和国家', '第九章 西半球的国家', '第十章 极地地区'],
        'L5': ['第六章 我们生活的大洲——亚洲', '第七章 我们邻近的地区和国家', '第八章 东半球其他的地区和国家', '第九章 西半球的国家', '第十章 极地地区']
    },
    '历史': {
        'L1': ['第一单元 史前时期：中国境内早期人类与文明的起源', '第二单元 夏商周时期：早期国家与社会变革', '第三单元 秦汉时期：统一多民族国家的建立和巩固', '第四单元 三国两晋南北朝时期：政权分立与民族交融'],
        'L2': ['第五单元 隋唐时期：繁荣与开放的时代', '第六单元 辽宋夏金元时期：民族关系发展和社会变化', '第七单元 明清时期：统一多民族国家的巩固与发展', '第八单元 中国开始沦为半殖民地半封建社会'],
        'L3': ['第五单元 隋唐时期：繁荣与开放的时代', '第六单元 辽宋夏金元时期：民族关系发展和社会变化', '第七单元 明清时期：统一多民族国家的巩固与发展', '第八单元 中国开始沦为半殖民地半封建社会'],
        'L4': ['第五单元 隋唐时期：繁荣与开放的时代', '第六单元 辽宋夏金元时期：民族关系发展和社会变化', '第七单元 明清时期：统一多民族国家的巩固与发展', '第八单元 中国开始沦为半殖民地半封建社会'],
        'L5': ['第五单元 隋唐时期：繁荣与开放的时代', '第六单元 辽宋夏金元时期：民族关系发展和社会变化', '第七单元 明清时期：统一多民族国家的巩固与发展', '第八单元 中国开始沦为半殖民地半封建社会']
    },
    '政治': {
        'L1': ['第一单元 成长的节拍', '第二单元 友谊的天空', '第三单元 师长情谊', '第四单元 生命的思考'],
        'L2': ['第五单元 青春时光', '第六单元 做情绪情感的主人', '第七单元 在集体中成长', '第八单元 走进法治天地'],
        'L3': ['第五单元 青春时光', '第六单元 做情绪情感的主人', '第七单元 在集体中成长', '第八单元 走进法治天地'],
        'L4': ['第五单元 青春时光', '第六单元 做情绪情感的主人', '第七单元 在集体中成长', '第八单元 走进法治天地'],
        'L5': ['第五单元 青春时光', '第六单元 做情绪情感的主人', '第七单元 在集体中成长', '第八单元 走进法治天地']
    }
}

def connect_db():
    """连接数据库"""
    return sqlite3.connect(DB_PATH)

def clear_existing_data():
    """清空现有数据"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("🔄 清空现有课程数据...")
    cursor.execute("DELETE FROM courses")
    courses_deleted = cursor.rowcount
    
    cursor.execute("DELETE FROM questions")
    questions_deleted = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    print(f"✅ 清空完成: 删除了 {courses_deleted} 门课程, {questions_deleted} 道题目")

def generate_courses():
    """生成所有课程数据"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("🔄 开始生成所有年级、所有学科的课程数据...")
    
    total_courses = 0
    
    for level, config in GRADE_CONFIGS.items():
        grade = config['grade']
        subjects = config['subjects']
        
        print(f"\n📚 处理 {grade} ({level}) 年级...")
        
        for subject in subjects:
            print(f"  📖 处理 {subject} 学科...")
            
            # 获取该学科该年级的章节
            chapters = SUBJECT_CHAPTERS.get(subject, {}).get(level, [])
            
            if not chapters:
                print(f"    ⚠️  没有找到 {subject} 在 {level} 的章节配置，跳过")
                continue
            
            subject_courses = 0
            
            for chapter in chapters:
                # 为每个章节生成2门课程（基础和应用）
                course_data = [
                    (subject, grade, level, chapter, "基础", f"{chapter}基础", 
                     f"学习{chapter}的基础概念和基本方法", 
                     f"{chapter}基础,{chapter}概念", "", "easy", 45, 1, 
                     datetime.now().isoformat(), datetime.now().isoformat()),
                    (subject, grade, level, chapter, "应用", f"{chapter}应用", 
                     f"通过练习掌握{chapter}的应用技巧", 
                     f"{chapter}应用,{chapter}练习", "", "medium", 45, 1, 
                     datetime.now().isoformat(), datetime.now().isoformat())
                ]
                
                cursor.executemany("""
                    INSERT INTO courses (
                        subject, grade, grade_level, chapter, section, title, 
                        content, knowledge_points, resources, difficulty, duration, is_active, created_at, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, course_data)
                
                subject_courses += len(course_data)
                total_courses += len(course_data)
            
            print(f"    ✅ {subject}: 添加了 {subject_courses} 门课程")
    
    conn.commit()
    conn.close()
    
    print(f"\n🎉 课程数据生成完成！")
    print(f"📊 总计生成: {total_courses} 门课程")

def generate_questions():
    """为每个课程生成练习题"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("\n🔄 开始生成练习题...")
    
    # 获取所有课程
    cursor.execute("SELECT course_id, subject, grade, grade_level, chapter, section, title FROM courses")
    courses = cursor.fetchall()
    
    total_questions = 0
    
    for course in courses:
        course_id, subject, grade, grade_level, chapter, section, title = course
        
        # 为每个课程生成3-5道练习题
        question_count = 3 if section == "基础" else 5
        
        for i in range(question_count):
            question_id = f"{subject}_{grade_level}_{chapter}_{section}_{i+1}_{int(datetime.now().timestamp())}"
            
            # 根据学科生成不同类型的题目
            if subject == "数学":
                question_content = f"关于{chapter}的{section}练习题目 {i+1}"
                answer = f"答案 {i+1}"
            elif subject == "语文":
                question_content = f"关于{chapter}的{section}语文练习 {i+1}"
                answer = f"语文答案 {i+1}"
            elif subject == "英语":
                question_content = f"关于{chapter}的{section}英语练习 {i+1}"
                answer = f"English Answer {i+1}"
            elif subject == "物理":
                question_content = f"关于{chapter}的{section}物理练习 {i+1}"
                answer = f"物理答案 {i+1}"
            elif subject == "化学":
                question_content = f"关于{chapter}的{section}化学练习 {i+1}"
                answer = f"化学答案 {i+1}"
            elif subject == "生物":
                question_content = f"关于{chapter}的{section}生物练习 {i+1}"
                answer = f"生物答案 {i+1}"
            elif subject == "地理":
                question_content = f"关于{chapter}的{section}地理练习 {i+1}"
                answer = f"地理答案 {i+1}"
            elif subject == "历史":
                question_content = f"关于{chapter}的{section}历史练习 {i+1}"
                answer = f"历史答案 {i+1}"
            elif subject == "政治":
                question_content = f"关于{chapter}的{section}政治练习 {i+1}"
                answer = f"政治答案 {i+1}"
            else:
                question_content = f"关于{chapter}的{section}练习 {i+1}"
                answer = f"答案 {i+1}"
            
            # 生成选择题选项
            options = [answer, f"选项B {i+1}", f"选项C {i+1}", f"选项D {i+1}"]
            
            question_data = (
                question_id, subject, grade, grade_level, chapter, 
                f"{chapter}知识点", "选择题", question_content, 
                str(options), answer, "medium", f"这是{chapter}的解题思路"
            )
            
            cursor.execute("""
                INSERT INTO questions (
                    question_id, subject, grade, grade_level, chapter, knowledge_point,
                    question_type, content, options, answer, difficulty, hint
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, question_data)
            
            total_questions += 1
    
    conn.commit()
    conn.close()
    
    print(f"✅ 练习题生成完成！")
    print(f"📊 总计生成: {total_questions} 道题目")

def verify_data():
    """验证生成的数据"""
    conn = connect_db()
    cursor = conn.cursor()
    
    print("\n🔍 验证生成的数据...")
    
    # 统计各年级各学科的课程数量
    cursor.execute("""
        SELECT grade_level, subject, COUNT(*) as course_count 
        FROM courses 
        GROUP BY grade_level, subject 
        ORDER BY grade_level, subject
    """)
    
    results = cursor.fetchall()
    
    print("\n📊 课程统计:")
    for level, subject, count in results:
        print(f"  {level} {subject}: {count} 门课程")
    
    # 统计题目数量
    cursor.execute("SELECT COUNT(*) FROM questions")
    question_count = cursor.fetchone()[0]
    print(f"\n📊 题目统计: {question_count} 道题目")
    
    conn.close()

def main():
    """主函数"""
    print("🚀 开始全面生成所有年级、所有学科的课程数据...")
    
    # 清空现有数据
    clear_existing_data()
    
    # 生成课程数据
    generate_courses()
    
    # 生成练习题
    generate_questions()
    
    # 验证数据
    verify_data()
    
    print("\n🎉 所有数据生成完成！")

if __name__ == '__main__':
    main()
