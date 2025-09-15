#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
扩充 L1-L5 多学科课程内容到 enhanced_ai_study.db
"""

import sqlite3
import json

DB_PATH = 'enhanced_ai_study.db'

LEVEL_TO_GRADE = {
    'L1': '小学三~四年级',
    'L2': '小学五~六年级',
    'L3': '初中一年级',
    'L4': '初中二年级',
    'L5': '初中三年级'
}

def insert_many(table, rows, conn):
    cur = conn.cursor()
    if table == 'courses':
        cur.executemany(
            '''INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration, is_active)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)''', rows)
    conn.commit()


def build_courses_payload():
    rows = []

    def add_course(subject, level, chapter, idx, title, content, kps, duration=40, diff='medium'):
        rows.append((
            subject,
            LEVEL_TO_GRADE[level],
            level,
            chapter,
            f"{chapter.split()[0][0]}.{idx}",
            title,
            content,
            json.dumps(kps),
            diff,
            duration
        ))

    # L1 数学/语文/英语（入门）
    for chapter, secs in [
        ('第一章 加减法', [('1.1 20以内加法', ['进位加法']), ('1.2 20以内减法', ['退位减法'])]),
        ('第二章 图形初步', [('2.1 认识三角形', ['三角形']), ('2.2 认识长方形正方形', ['长方形','正方形'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('数学','L1',chapter,i,t,f'学习{t}的基本方法与练习',kps,30,'easy')

    for chapter, secs in [
        ('第一单元 识字与写字', [('1.1 常用偏旁部首', ['偏旁部首']), ('1.2 正确笔顺', ['笔顺'])]),
        ('第二单元 阅读启蒙', [('2.1 看图说话', ['观察','表述']), ('2.2 简短故事', ['人物','情节'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('语文','L1',chapter,i,t,f'通过范例掌握{t}',kps,25,'easy')

    for chapter, secs in [
        ('Unit 1 Phonics', [('1.1 Vowels', ['vowels']), ('1.2 Consonants', ['consonants'])]),
        ('Unit 2 Greetings', [('2.1 Hello & Goodbye', ['greetings']), ('2.2 Self-introduction', ['name','age'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('英语','L1',chapter,i,t,f'掌握{t}常用表达',kps,20,'easy')

    # L2 数学/语文/英语（进阶）
    for chapter, secs in [
        ('第一章 分数基础', [('1.1 认识分数', ['分数含义']), ('1.2 同分母分数加减', ['同分母加减'])]),
        ('第二章 百分数与比例', [('2.1 百分数概念', ['百分数']), ('2.2 比与比例', ['比','比例'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('数学','L2',chapter,i,t,f'{t}的定义与应用题',kps,35,'medium')

    # L3 英语/语文补充
    for chapter, secs in [
        ('Unit 3 Grammar Basics', [('3.1 Tenses Overview', ['present','past']), ('3.2 Subject-Verb Agreement', ['SVA'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('英语','L3',chapter,i,t,f'掌握{t}',kps,30,'medium')

    # L5 数学/物理/化学（提高）
    for chapter, secs in [
        ('第一章 二次函数综合', [('1.3 与方程联立', ['联立']), ('1.4 最值与图像', ['最值','开口'])])
    ]:
        for i,(t,kps) in enumerate(secs,3):
            add_course('数学','L5',chapter,i,t,f'{t}专题训练',kps,45,'hard')

    for chapter, secs in [
        ('第一章 电学基础', [('1.1 欧姆定律', ['欧姆定律']), ('1.2 电功率', ['电功率'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('物理','L5',chapter,i,t,f'{t}公式与应用',kps,45,'hard')

    for chapter, secs in [
        ('第一章 有机化学入门', [('1.1 烷烃', ['烷烃']), ('1.2 烯烃', ['烯烃'])])
    ]:
        for i,(t,kps) in enumerate(secs,1):
            add_course('化学','L5',chapter,i,t,f'{t}结构与性质',kps,45,'hard')

    return rows


def main():
    conn = sqlite3.connect(DB_PATH)
    rows = build_courses_payload()
    insert_many('courses', rows, conn)
    conn.close()
    print(f"✅ 扩充课程完成，共新增 {len(rows)} 条")

if __name__ == '__main__':
    main()
