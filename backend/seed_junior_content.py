#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为初中阶段（L3-L5）六大学科批量插入课程与部分题目解析
目标学科：数学、语文、英语、物理、化学、生物
"""

import sqlite3
import json
from typing import List, Dict, Tuple

DB = 'enhanced_ai_study.db'

LEVEL_TO_GRADE = {
    'L3': '初中一年级',
    'L4': '初中二年级',
    'L5': '初中三年级'
}

CourseRow = Tuple[str, str, str, str, str, str, str, str, int]
QuestionRow = Tuple[str, str, str, str, str, str, str, str, str, str, str, int, int]
SolutionRow = Tuple[str, str, str, str, str, str, int]


def insert_courses(rows: List[CourseRow], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration, is_active)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'medium', ?, 1)''',
        [(s, LEVEL_TO_GRADE[l], l, chap, sec, title, content, json.dumps(kps), duration)
         for (s, l, chap, sec, title, content, kps, difficulty, duration) in rows]
    )
    conn.commit()
    return cur.rowcount


def insert_questions(rows: List[QuestionRow], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT OR REPLACE INTO questions
           (question_id, subject, grade, grade_level, source, exam_year, exam_type, chapter, knowledge_point, question_type, content, answer, difficulty, score, estimated_time)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'medium', ?, ?)''',
        [(qid, subj, LEVEL_TO_GRADE[level], level, '本地题库', None, '练习', chap, kp, qtype, content, answer, score, est)
         for (qid, subj, level, chap, kp, qtype, content, answer, score, est) in rows]
    )
    conn.commit()
    return cur.rowcount


def insert_solutions(rows: List[SolutionRow], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT OR REPLACE INTO solutions
           (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated)
           VALUES (?, ?, ?, ?, ?, ?, 1)''',
        [(qid, json.dumps(kps), steps, keys, mistakes, tips) for (qid, kps, steps, keys, mistakes, tips, ai) in rows]
    )
    conn.commit()
    return cur.rowcount


def build_junior_courses() -> List[CourseRow]:
    data: List[CourseRow] = []

    def add(s, l, chap, idx, title, kps, minutes=40, difficulty='medium', desc=None):
        section = f"{chap.split()[0][0]}.{idx}"
        content = desc or f"学习{title}的核心概念与典型例题，掌握{', '.join(kps)}。"
        data.append((s, l, chap, section, title, content, kps, difficulty, minutes))

    # 数学 L3-L5 追加
    for chap, secs in [
        ('第三章 一元一次方程', [('3.1 基本解法', ['移项','合并同类项']), ('3.2 应用题', ['列方程'])]),
        ('第四章 比例与函数雏形', [('4.1 比例式', ['比例式']), ('4.2 y=kx', ['正比例函数'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('数学','L3',chap,i,t,kps)

    for chap, secs in [
        ('第三章 勾股定理', [('3.1 定理与证明', ['直角三角形','勾股']), ('3.2 应用', ['斜边','直角边'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('数学','L4',chap,i,t,kps)

    for chap, secs in [
        ('第二章 三角函数初步', [('2.1 定义与弧度', ['正弦','余弦']), ('2.2 常见恒等式', ['诱导公式'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('数学','L5',chap,i,t,kps)

    # 物理 L3-L5
    for chap, secs in [
        ('第一章 物理世界', [('1.1 物理量与测量', ['长度','时间']), ('1.2 误差与有效数字', ['误差'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('物理','L3',chap,i,t,kps,35)

    for chap, secs in [
        ('第三章 压强与浮力', [('3.1 液体压强', ['帕斯卡定律']), ('3.2 阿基米德原理', ['浮力'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('物理','L4',chap,i,t,kps,45)

    for chap, secs in [
        ('第三章 电学综合', [('3.1 基尔霍夫定律', ['回路','节点']), ('3.2 功率与效率', ['功率','效率'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('物理','L5',chap,i,t,kps,45)

    # 化学 L3-L5
    for chap, secs in [
        ('第一章 走进化学', [('1.1 物质与变化', ['物理变化','化学变化']), ('1.2 实验基本操作', ['加热','过滤'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('化学','L3',chap,i,t,kps,35)

    for chap, secs in [
        ('第三章 化学计算', [('3.1 相对分子质量', ['摩尔质量']), ('3.2 物质的量', ['n=','阿伏伽德罗'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('化学','L4',chap,i,t,kps,45)

    for chap, secs in [
        ('第二章 有机化学基础', [('2.3 醇与醚', ['醇','醚']), ('2.4 羧酸与酯', ['羧酸','酯'])])
    ]:
        for i,(t,kps) in enumerate(secs,3):
            add('化学','L5',chap,i,t,kps,45)

    # 语文 L3-L5
    for chap, secs in [
        ('文言文阅读入门', [('1.1 常见通假字', ['通假字']), ('1.2 句式与翻译', ['判断句','被动句'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('语文','L3',chap,i,t,kps,30)

    for chap, secs in [
        ('古诗词鉴赏', [('2.1 意象与情感', ['意象','情感']), ('2.2 表达技巧', ['对仗','用典'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('语文','L4',chap,i,t,kps,35)

    for chap, secs in [
        ('议论文写作', [('3.1 立论与论证', ['立论','论据']), ('3.2 结构与语言', ['结构','语言'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('语文','L5',chap,i,t,kps,40)

    # 英语 L3-L5
    for chap, secs in [
        ('Reading Skills', [('1.1 Main Idea', ['main idea']), ('1.2 Inference', ['inference'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('英语','L3',chap,i,t,kps,30)

    for chap, secs in [
        ('Writing Skills', [('2.1 Argumentative', ['argument']), ('2.2 Narrative', ['narrative'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('英语','L4',chap,i,t,kps,35)

    for chap, secs in [
        ('Grammar Advanced', [('3.1 Non-finite Verbs', ['non-finite']), ('3.2 Subjunctive Mood', ['subjunctive'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('英语','L5',chap,i,t,kps,40)

    # 生物 L3-L5
    for chap, secs in [
        ('生命的结构层次', [('1.1 细胞结构', ['细胞核','细胞质']), ('1.2 组织与器官', ['组织','器官'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('生物','L3',chap,i,t,kps,30)

    for chap, secs in [
        ('遗传与变异', [('2.1 孟德尔定律', ['分离','自由组合']), ('2.2 人类遗传病', ['遗传病'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('生物','L4',chap,i,t,kps,35)

    for chap, secs in [
        ('生态系统', [('3.1 能量流动', ['能量流动']), ('3.2 物质循环', ['物质循环'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add('生物','L5',chap,i,t,kps,40)

    return data


def build_sample_questions_and_solutions() -> Tuple[List[QuestionRow], List[SolutionRow]]:
    qs: List[QuestionRow] = []
    sols: List[SolutionRow] = []

    # L4 数学 二次根式 / 一元二次方程 5题
    base = [
        ('MATH_L4_QR_%02d' % i, '数学', 'L4', '第一章 二次根式', '二次根式', '选择题', f'已知a>0，化简√(a^2)的结果是？', 'A. a', 5, 3)
        for i in range(1,3)
    ] + [
        ('MATH_L4_EQ_%02d' % i, '数学', 'L4', '第二章 一元二次方程', '配方法', '解答题', '用配方法解方程：x^2-4x-5=0', 'x=5或x=-1', 8, 8)
        for i in range(1,4)
    ]
    qs.extend(base)
    for qid, subj, level, chap, kp, qtype, content, answer, score, est in base:
        steps = '1. 变形整理\n2. 套用定义/公式\n3. 化简或解得结果'
        sols.append((qid, [kp], steps, '二次根式/配方法', '漏解情况', '注意条件与判别式', 1))

    # L4 物理 浮力 2题
    pset = [
        ('PHYS_L4_BUOY_01', '物理', 'L4', '第三章 压强与浮力', '浮力', '计算题', '密度为ρ的物体体积V完全浸没于液体中，浮力大小为？', 'ρgV', 6, 5),
        ('PHYS_L4_BUOY_02', '物理', 'L4', '第三章 压强与浮力', '浮力', '选择题', '下列关于浮力的说法正确的是？', 'A. 浮力方向竖直向上', 5, 3)
    ]
    qs.extend(pset)
    for qid, subj, level, chap, kp, qtype, content, answer, score, est in pset:
        sols.append((qid, [kp], '1. 受力分析\n2. 应用阿基米德原理', '浮力=排开液体的重力', '方向/大小混淆', '画出受力图', 1))

    return qs, sols


def main():
    conn = sqlite3.connect(DB)
    # 课程
    course_rows = build_junior_courses()
    c = insert_courses(course_rows, conn)
    # 题目与解析
    q_rows, s_rows = build_sample_questions_and_solutions()
    q = insert_questions(q_rows, conn)
    s = insert_solutions(s_rows, conn)
    conn.close()
    print(f"✅ 初中阶段课程新增 {c} 条，题目 {q} 条，解析 {s} 条")

if __name__ == '__main__':
    main()
