#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量为初中阶段数学(L3/L5)与理科(L3-L5 物理/化学/生物)插入题库与解析
每个目标主题约插入5题，便于前端练习展示。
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

Question = Tuple[str, str, str, str, str, str, str, str, int, int]
Solution = Tuple[str, List[str], str, str, str, str]


def insert_questions(qs: List[Question], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT OR REPLACE INTO questions
           (question_id, subject, grade, grade_level, source, chapter, knowledge_point, question_type, content, answer, difficulty, score, estimated_time, is_active)
           VALUES (?, ?, ?, ?, '本地题库', ?, ?, ?, ?, ?, 'medium', ?, ?, 1)''',
        [(
            qid, subj, LEVEL_TO_GRADE[level], level,
            chap, kp, qtype, content, answer, score, etime
        ) for (qid, subj, level, chap, kp, qtype, content, answer, score, etime) in qs]
    )
    conn.commit()
    return cur.rowcount


def insert_solutions(solutions: List[Solution], conn: sqlite3.Connection) -> int:
    cur = conn.cursor()
    cur.executemany(
        '''INSERT OR REPLACE INTO solutions
           (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated, rating)
           VALUES (?, ?, ?, ?, ?, ?, 1, 0)''',
        [(
            qid, json.dumps(kps), steps, keys, mistakes, tips
        ) for (qid, kps, steps, keys, mistakes, tips) in solutions]
    )
    conn.commit()
    return cur.rowcount


def build_for_topic(prefix: str, subj: str, level: str, chap: str, kp: str, qtype: str, stem_tmpl: str, answer_tmpl: str) -> Tuple[List[Question], List[Solution]]:
    qs: List[Question] = []
    sols: List[Solution] = []
    for i in range(1, 6):
        qid = f"{prefix}_{i:02d}"
        content = stem_tmpl.format(i=i)
        answer = answer_tmpl
        qs.append((qid, subj, level, chap, kp, qtype, content, answer, 5 + (i % 3), 4 + (i % 3)))
        sols.append((qid, [kp], '1) 审题\n2) 套用定义/规律\n3) 代入计算\n4) 校验结果', kp, '概念/单位混淆', '列式与单位要一致'))
    return qs, sols


def main():
    conn = sqlite3.connect(DB)

    all_qs: List[Question] = []
    all_sols: List[Solution] = []

    # 数学 L3 一元一次方程 & 比例式
    for chap, kp in [('第三章 一元一次方程', '移项'), ('第四章 比例与函数雏形', '比例式')]:
        qs, sols = build_for_topic('MATH_L3', '数学', 'L3', chap, kp, '解答题', '第{i}题：解一元一次方程或比例式示例。', 'x=示例')
        all_qs += qs; all_sols += sols

    # 数学 L5 三角函数
    qs, sols = build_for_topic('MATH_L5_TRI', '数学', 'L5', '第二章 三角函数初步', '正弦/余弦', '选择题', '第{i}题：已知角θ，sinθ与cosθ性质判断。', 'A')
    all_qs += qs; all_sols += sols

    # 物理 L3 物理量与测量
    qs, sols = build_for_topic('PHYS_L3_MEAS', '物理', 'L3', '第一章 物理世界', '测量', '选择题', '第{i}题：测量与误差基本判断。', 'A')
    all_qs += qs; all_sols += sols

    # 物理 L4 浮力（补充）
    qs, sols = build_for_topic('PHYS_L4_BUOY', '物理', 'L4', '第三章 压强与浮力', '浮力', '计算题', '第{i}题：浮力=ρgV的计算应用。', 'ρgV')
    all_qs += qs; all_sols += sols

    # 化学 L4 化学计算
    qs, sols = build_for_topic('CHEM_L4_CALC', '化学', 'L4', '第三章 化学计算', '摩尔与配平', '计算题', '第{i}题：化学式量与物质的量计算。', '示例数值')
    all_qs += qs; all_sols += sols

    # 生物 L4 遗传与变异
    qs, sols = build_for_topic('BIO_L4_GENE', '生物', 'L4', '遗传与变异', '孟德尔定律', '选择题', '第{i}题：分离/自由组合规律判断。', 'A')
    all_qs += qs; all_sols += sols

    qcount = insert_questions(all_qs, conn)
    scount = insert_solutions(all_sols, conn)
    conn.close()
    print(f"✅ 题目新增 {qcount} 条，解析新增 {scount} 条")

if __name__ == '__main__':
    main()
