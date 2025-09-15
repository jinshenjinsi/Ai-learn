#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为 enhanced_ai_study.db 批量插入学习内容（课程）示例数据
覆盖 L1-L5：数学、语文、英语、物理、化学 的若干章节
"""

import sqlite3
import json
from typing import List, Dict

DB_PATH = 'enhanced_ai_study.db'

LEVEL_TO_GRADE = {
    'L1': '小学三~四年级',
    'L2': '小学五~六年级',
    'L3': '初中一年级',
    'L4': '初中二年级',
    'L5': '初中三年级'
}

def insert_courses(courses: List[Dict]):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    for c in courses:
        cur.execute(
            '''INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration, is_active)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)''',
            (
                c['subject'], c['grade'], c['grade_level'],
                c['chapter'], c['section'], c['title'],
                c['content'], json.dumps(c.get('knowledge_points', [])),
                c.get('difficulty', 'medium'), c.get('duration', 40)
            )
        )
    conn.commit()
    conn.close()


def build_courses() -> List[Dict]:
    data: List[Dict] = []

    # 数学 L3-L5 示例（含L4，解决前端404）
    math_chapters = {
        'L3': [
            ('第一章 有理数', [
                ('1.1 正数与负数', '理解正负数的定义，掌握数轴表示方法', ['正数', '负数', '数轴']),
                ('1.2 有理数的加减', '掌握有理数加减法则与应用', ['有理数加法', '有理数减法'])
            ]),
            ('第二章 整式及其加减', [
                ('2.1 整式的概念', '理解整式、单项式、多项式', ['整式', '单项式', '多项式']),
                ('2.2 整式的加减', '会同类项合并与去括号', ['同类项', '去括号'])
            ])
        ],
        'L4': [
            ('第一章 二次根式', [
                ('1.1 二次根式的概念', '理解二次根式与最简二次根式', ['二次根式', '最简二次根式']),
                ('1.2 二次根式的运算', '会进行二次根式的加减乘除', ['二次根式运算'])
            ]),
            ('第二章 一元二次方程', [
                ('2.1 配方法', '掌握配方法求根', ['配方法']),
                ('2.2 求根公式法', '熟练使用求根公式并判断根的情况', ['求根公式', '判别式'])
            ])
        ],
        'L5': [
            ('第一章 二次函数', [
                ('1.1 二次函数概念', '理解一般式与图像开口', ['二次函数', '开口方向']),
                ('1.2 顶点式与配方法', '会将一般式化为顶点式并分析性质', ['顶点式', '配方法'])
            ])
        ]
    }

    for level, chapters in math_chapters.items():
        for chap, sections in chapters:
            for idx, (sec_title, content, kps) in enumerate(sections, start=1):
                data.append({
                    'subject': '数学',
                    'grade': LEVEL_TO_GRADE[level],
                    'grade_level': level,
                    'chapter': chap,
                    'section': f'{chap.split()[0][0]}.{idx}',
                    'title': sec_title,
                    'content': content,
                    'knowledge_points': kps,
                    'difficulty': 'medium',
                    'duration': 40
                })

    # 语文 L4 示例
    chinese_sections = [
        ('第一单元 文言文阅读', [
            ('1.1 常见实词', '掌握常见文言实词含义与用法', ['文言实词']),
            ('1.2 常见虚词', '掌握常见文言虚词用法', ['文言虚词'])
        ]),
        ('第二单元 现代文写作', [
            ('2.1 记叙文写作', '明确叙事要素与结构', ['叙事要素']),
            ('2.2 说明文写作', '会围绕中心有条理地说明', ['说明顺序'])
        ])
    ]
    for chap, sections in chinese_sections:
        for idx, (sec_title, content, kps) in enumerate(sections, start=1):
            data.append({
                'subject': '语文',
                'grade': LEVEL_TO_GRADE['L4'],
                'grade_level': 'L4',
                'chapter': chap,
                'section': f'{chap.split()[0][0]}.{idx}',
                'title': sec_title,
                'content': content,
                'knowledge_points': kps,
                'difficulty': 'medium',
                'duration': 45
            })

    # 英语 L4 示例
    english_sections = [
        ('Unit 1 Writing', [
            ('1.1 Paragraph Structure', '掌握段落三要素：主题句、支持句、结尾句', ['topic sentence', 'supporting details']),
            ('1.2 Cohesion', '学会连接词与指代提升衔接', ['cohesion', 'linking words'])
        ]),
        ('Unit 2 Reading', [
            ('2.1 Skimming & Scanning', '掌握快速阅读技巧', ['skimming', 'scanning'])
        ])
    ]
    for chap, sections in english_sections:
        for idx, (sec_title, content, kps) in enumerate(sections, start=1):
            data.append({
                'subject': '英语',
                'grade': LEVEL_TO_GRADE['L4'],
                'grade_level': 'L4',
                'chapter': chap,
                'section': f'{chap.split()[0][0]}.{idx}',
                'title': sec_title,
                'content': content,
                'knowledge_points': kps,
                'difficulty': 'medium',
                'duration': 40
            })

    # 物理 L4 示例
    physics_sections = [
        ('第一章 力与运动', [
            ('1.1 牛顿第一定律', '理解惯性与平衡状态', ['惯性', '平衡']),
            ('1.2 二力平衡', '会判断受力与合力', ['受力分析'])
        ]),
        ('第二章 简单电路', [
            ('2.1 电路基本元件', '认识电源、用电器、开关等', ['电源', '用电器']),
            ('2.2 串并联', '理解串联与并联特性', ['串联', '并联'])
        ])
    ]
    for chap, sections in physics_sections:
        for idx, (sec_title, content, kps) in enumerate(sections, start=1):
            data.append({
                'subject': '物理',
                'grade': LEVEL_TO_GRADE['L4'],
                'grade_level': 'L4',
                'chapter': chap,
                'section': f'{chap.split()[0][0]}.{idx}',
                'title': sec_title,
                'content': content,
                'knowledge_points': kps,
                'difficulty': 'medium',
                'duration': 45
            })

    # 化学 L4 示例
    chemistry_sections = [
        ('第一章 化学方程式', [
            ('1.1 化学式与配平', '掌握化学方程式书写与配平', ['化学式', '配平']),
            ('1.2 质量守恒', '理解质量守恒定律', ['质量守恒'])
        ]),
        ('第二章 酸碱盐', [
            ('2.1 酸碱中和', '理解中和反应现象与本质', ['中和反应']),
            ('2.2 盐的性质', '认识常见盐类性质', ['盐类'])
        ])
    ]
    for chap, sections in chemistry_sections:
        for idx, (sec_title, content, kps) in enumerate(sections, start=1):
            data.append({
                'subject': '化学',
                'grade': LEVEL_TO_GRADE['L4'],
                'grade_level': 'L4',
                'chapter': chap,
                'section': f'{chap.split()[0][0]}.{idx}',
                'title': sec_title,
                'content': content,
                'knowledge_points': kps,
                'difficulty': 'medium',
                'duration': 45
            })

    return data


def main():
    courses = build_courses()
    insert_courses(courses)
    print(f"✅ 已插入课程记录 {len(courses)} 条到 {DB_PATH}")

if __name__ == '__main__':
    main()
