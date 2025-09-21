#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为初中阶段（L3-L5）插入与人教版课本同步的课程结构
覆盖学科：数学、语文、英语、物理、化学、生物
教材：七年级上/下、八年级上/下、九年级（对应L3-L5）
"""

import sqlite3
import json
from typing import List, Dict, Tuple

DB = 'data/enhanced_ai_study.db'

GRADE_LEVEL_MAP = {
    '七年级上': 'L3',
    '七年级下': 'L3',
    '八年级上': 'L4',
    '八年级下': 'L4',
    '九年级': 'L5'
}

TEXTBOOK_OUTLINES = {
    '数学': {
        '七年级上': [
            ('第一章 有理数', ['1.1 正数与负数','1.2 有理数的加减']),
            ('第二章 整式的加减', ['2.1 整式概念','2.2 同类项合并'])
        ],
        '七年级下': [
            ('第三章 一元一次方程', ['3.1 方程解法','3.2 应用题建模'])
        ],
        '八年级上': [
            ('第一章 勾股定理', ['1.1 定理与证明','1.2 应用']),
            ('第二章 二次根式', ['2.1 二次根式的概念','2.2 二次根式的运算'])
        ],
        '八年级下': [
            ('第三章 一元二次方程', ['3.1 配方法','3.2 求根公式'])
        ],
        '九年级': [
            ('第一章 二次函数', ['1.1 基本概念','1.2 图像与性质'])
        ]
    },
    '物理': {
        '八年级上': [
            ('第一章 机械运动', ['1.1 长度与时间的测量','1.2 速度']),
            ('第二章 力', ['2.1 力的作用效果','2.2 二力平衡'])
        ],
        '八年级下': [
            ('第三章 压强与浮力', ['3.1 压强','3.2 浮力与阿基米德原理'])
        ],
        '九年级': [
            ('第四章 电学基础', ['4.1 欧姆定律','4.2 电功率'])
        ]
    },
    '化学': {
        '九年级': [
            ('第一章 走进化学', ['1.1 物质与变化','1.2 实验基本操作']),
            ('第二章 化学方程式', ['2.1 化学式与配平','2.2 质量守恒'])
        ]
    },
    '生物': {
        '七年级上': [
            ('第一章 生物与环境', ['1.1 生命的基本特征','1.2 生命的层次结构'])
        ],
        '八年级上': [
            ('第二章 遗传与变异', ['2.1 孟德尔定律','2.2 人类遗传病'])
        ],
        '九年级': [
            ('第三章 生态系统', ['3.1 能量流动','3.2 物质循环'])
        ]
    },
    '语文': {
        '七年级上': [
            ('第一单元 文言文初读', ['1.1 常见实词','1.2 常见虚词'])
        ],
        '八年级下': [
            ('第二单元 古诗词鉴赏', ['2.1 意象与情感','2.2 表达技巧'])
        ],
        '九年级': [
            ('第三单元 议论文写作', ['3.1 立论与论证','3.2 结构与语言'])
        ]
    },
    '英语': {
        '七年级上': [
            ('Unit 1 Phonics', ['1.1 Vowels','1.2 Consonants'])
        ],
        '八年级上': [
            ('Unit 2 Reading Skills', ['2.1 Main Idea','2.2 Inference'])
        ],
        '九年级': [
            ('Unit 3 Writing', ['3.1 Argumentative','3.2 Narrative'])
        ]
    }
}


def insert_courses(rows: List[Tuple], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration, is_active)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'medium', ?, 1)''', rows
    )
    conn.commit()
    return cur.rowcount


def main():
    conn = sqlite3.connect(DB)
    total = 0
    for subject, book in TEXTBOOK_OUTLINES.items():
        for textbook, chapters in book.items():
            level = GRADE_LEVEL_MAP[textbook]
            rows: List[Tuple] = []
            for chap, sections in chapters:
                for idx, sec in enumerate(sections, 1):
                    chapter_full = f"{textbook}·{chap}"
                    section_code = f"{chap.split()[0][0]}.{idx}"
                    title = sec
                    content = f"同步课本：{textbook} {chap} - {sec} 知识要点讲解与例题。"
                    kps = json.dumps([sec])
                    rows.append((
                        subject,
                        textbook,
                        level,
                        chapter_full,
                        section_code,
                        title,
                        content,
                        kps,
                        40
                    ))
            if rows:
                total += insert_courses(rows, conn)
    conn.close()
    print(f"✅ 同步教材课程新增 {total} 条")

if __name__ == '__main__':
    main()
