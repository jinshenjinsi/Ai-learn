#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为八年级上核心章节一次性写入“真实题干+规范选项+解析”示例题库：
- 数学 八年级上·第一章 勾股定理
- 物理 八年级上·第一章 机械运动
- 化学 第一章 化学方程式

每章按难度 easy/medium/hard 各插入10题（合计每章30题）。
"""
import sqlite3
import json
from typing import List, Dict, Tuple
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(os.path.join(__file__, '..')))
DB_PATH = os.path.join(PROJECT_ROOT, 'enhanced_ai_study.db')

LEVEL = 'L4'
GRADE = '初中二年级'

def ensure_tables(conn: sqlite3.Connection):
    cur = conn.cursor()
    # solutions 表可能已存在，这里创建以防缺失
    cur.execute('''
    CREATE TABLE IF NOT EXISTS solutions (
        question_id VARCHAR(50) PRIMARY KEY,
        knowledge_points TEXT,
        step_by_step_solution TEXT,
        key_concepts TEXT,
        common_mistakes TEXT,
        tips TEXT,
        ai_generated INTEGER DEFAULT 1,
        rating INTEGER DEFAULT 0
    )
    ''')
    conn.commit()

def make_choice(options: List[str], answer_index: int) -> Tuple[str, str]:
    return json.dumps(options, ensure_ascii=False), ['A','B','C','D'][answer_index]

def insert_batch(conn: sqlite3.Connection, rows: List[Dict]):
    cur = conn.cursor()
    cur.executemany('''
        INSERT OR REPLACE INTO questions
        (question_id, subject, grade, grade_level, source, exam_year, exam_type, chapter, knowledge_point,
         question_type, content, options, answer, difficulty, score, estimated_time, hint, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', [(
        r['question_id'], r['subject'], GRADE, LEVEL, '教材同步题库', None, None, r['chapter'], r['kp'],
        r['qtype'], r['content'], r['options'], r['answer'], r['difficulty'], r['score'], r['etime'], r.get('hint')
    ) for r in rows])

    # 解析
    cur.executemany('''
        INSERT OR REPLACE INTO solutions
        (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated, rating)
        VALUES (?, ?, ?, ?, ?, ?, 1, 0)
    ''', [(
        r['question_id'], json.dumps([r['kp']], ensure_ascii=False), r['steps'], r['keys'], r['mistakes'], r['tips']
    ) for r in rows])
    conn.commit()

def build_math_pythagoras():
    chapter = '八年级上·第一章 勾股定理'
    subject = '数学'
    rows = []
    base_stem = '在直角三角形ABC中，∠C=90°，a=BC，b=AC，c=AB。已知{known}，求{ask}。'
    kps = '勾股定理/勾股逆定理/勾股数应用'
    # 为每个难度准备10道互不相同的数值题
    easy_pairs = [(3,4,5),(6,8,10),(5,12,13),(8,15,17),(7,24,25),(9,12,15),(12,16,20),(15,20,25),(10,24,26),(9,40,41)]
    medium_triplets = [(13,5,12),(25,7,24),(17,8,15),(29,20,21),(37,12,35),(41,9,40),(65,16,63),(85,13,84),(97,36,91),(61,11,60)]  # (c,b,a)
    hard_sets = [(24,25,7),(40,41,9),(12,13,5),(45,51,24),(84,85,13),(20,29,21),(48,50,14),(28,35,21),(63,65,16),(56,65,33)] # (b,c,a)
    for i, (a,b,c) in enumerate(easy_pairs, start=1):
        stem = base_stem.format(known=f'a={a}, b={b}', ask='斜边c的长度')
        correct = str(c)
        distractors = sorted({str(c+1), str(max(c-1,1)), str(b)})
        options = [correct] + distractors[:3]
        options_json, ans = make_choice(options, 0)
        rows.append({
            'question_id': f'MATH_L4_PYTH_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '勾股定理', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'easy', 'score': 6, 'etime': 5,
            'steps': f'1) c^2=a^2+b^2\n2) c^2={a*a}+{b*b}={a*a+b*b}\n3) c={c}', 'keys': '直角三角形/平方和/平方差', 'mistakes': '把c当直角边; 计算错误', 'tips': '先写出公式再代入',
        })
    for i, (c,b,a) in enumerate(medium_triplets, start=1):
        stem = base_stem.format(known=f'c={c}, b={b}', ask='边a的长度及是否为勾股数')
        correct = f'{a}，且为勾股数'
        options = [correct, f'{a}，不是勾股数', f'{max(a-1,1)}，且为勾股数', f'{a+1}，不是勾股数']
        options_json, ans = make_choice(options, 0)
        rows.append({
            'question_id': f'MATH_L4_PYTH_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '勾股定理', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'medium', 'score': 8, 'etime': 7,
            'steps': f'1) a^2=c^2-b^2={c*c}-{b*b}={c*c-b*b}\n2) a={a}\n3) ({b},{a},{c})为勾股数组', 'keys': '直角三角形/平方差', 'mistakes': '差写成和; 忘记开平方', 'tips': '先算平方差再开方',
        })
    for i, (b,c,a) in enumerate(hard_sets, start=1):
        stem = base_stem.format(known=f'边长为整数，b={b}, c={c}', ask='a与三角形面积S')
        S = a*b//2
        options = [f'{a} 和 {S}', f'{a} 和 {S - 14}', f'{a+2} 和 {S}', f'{a+1} 和 {S+36}']
        options_json, ans = make_choice(options, 0)
        rows.append({
            'question_id': f'MATH_L4_PYTH_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '勾股定理应用', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'hard', 'score': 10, 'etime': 9,
            'steps': f'1) a^2=c^2-b^2={c*c}-{b*b}={c*c-b*b} => a={a}\n2) S=ab/2={a}*{b}/2={S}', 'keys': '平方差/面积公式', 'mistakes': '面积少除以2; 开平方错误', 'tips': '先求a再代入面积',
        })
    return rows

def build_physics_motion():
    chapter = '八年级上·第一章 机械运动'
    subject = '物理'
    rows = []
    easy_vt = [(2,5),(3,6),(4,3),(5,4),(1.5,8),(2.5,7),(3.5,4),(6,2),(2,9),(4.2,5)]
    for i,(v,t) in enumerate(easy_vt, start=1):
        s = v*t
        stem = f'匀速直线运动中，路程s=vt。小车以{v}m/s匀速行驶{t}s，位移为多少？'
        options_json, ans = make_choice([f'{s} m', f'{s+2} m', f'{max(s-1,0)} m', f'{v} m'], 0)
        rows.append({'question_id': f'PHYS_L4_MOTION_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '速度/位移', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'easy', 'score': 6, 'etime': 5,
            'steps': f's=vt={v}×{t}={s} m', 'keys': '匀速公式', 'mistakes': '把s当v; 单位混乱', 'tips': '注意单位一致'})
    for i, slope in enumerate([1.5,2,2.5,3,3.5,4,4.5,5,6,8], start=1):
        stem = f'物体做直线运动，位移-时间图象为直线且斜率为{slope} m/s，表示什么物理量？其意义？'
        options_json, ans = make_choice(['速度，表示每秒位移'+str(slope)+'m','加速度，速度每秒增加','路程，每秒'+str(slope)+'m','密度，'+str(slope)], 0)
        rows.append({'question_id': f'PHYS_L4_MOTION_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': 's-t图/速度', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'medium', 'score': 8, 'etime': 7,
            'steps': 's-t直线斜率为速度v，斜率大小即速度', 'keys': '图象物理意义', 'mistakes': '把斜率当加速度', 'tips': '识别坐标轴含义'})
    for i, (a,t) in enumerate([(0.5,5),(1,4),(1.2,5),(0.8,6),(0.6,7),(0.4,8),(1.5,3),(2,2),(0.3,10),(1.8,4)], start=1):
        v = a*t
        s = 0.5*a*t*t
        stem = f'一物体初速度为0，加速度{a}m/s²，求{t}s末速度与位移。'
        options_json, ans = make_choice([f'{v} m/s 与 {s} m', f'{v} m/s 与 {s+2} m', f'{v+1} m/s 与 {s} m', f'{max(v-0.5,0)} m/s 与 {s} m'], 0)
        rows.append({'question_id': f'PHYS_L4_MOTION_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '匀加速/公式', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
            'difficulty': 'hard', 'score': 10, 'etime': 9,
            'steps': f'v=at={a}×{t}={v}; s=1/2at²=0.5×{a}×{t}²={s}', 'keys': 'v-t与位移公式', 'mistakes': 's忘记1/2', 'tips': '按公式逐步代入'})
    return rows

def build_chem_equation():
    chapter = '第一章 化学方程式'
    subject = '化学'
    rows = []
    easy_list = [
        ('配平化学方程式：Fe + O2 → Fe2O3', '4Fe + 3O2 → 2Fe2O3'),
        ('配平：H2 + O2 → H2O', '2H2 + O2 → 2H2O'),
        ('配平：Mg + O2 → MgO', '2Mg + O2 → 2MgO'),
        ('配平：S + O2 → SO2', 'S + O2 → SO2'),
        ('配平：N2 + H2 → NH3', 'N2 + 3H2 → 2NH3'),
        ('配平：Na + Cl2 → NaCl', '2Na + Cl2 → 2NaCl'),
        ('配平：Ca + O2 → CaO', '2Ca + O2 → 2CaO'),
        ('配平：Al + O2 → Al2O3', '4Al + 3O2 → 2Al2O3'),
        ('配平：C + O2 → CO2', 'C + O2 → CO2'),
        ('配平：H2 + Cl2 → HCl', 'H2 + Cl2 → 2HCl'),
    ]
    for i,(stem,correct) in enumerate(easy_list, start=1):
        options = [correct, correct.replace('2',''), correct.replace('→','→ '), correct.replace(' + ',' +  ')]
        options_json, ans = make_choice(options, 0)
        rows.append({'question_id': f'CHEM_L4_EQ_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
                     'kp': '配平', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
                     'difficulty': 'easy', 'score': 6, 'etime': 5,
                     'steps': '按元素守恒配平各元素原子数', 'keys': '守恒/最简整数比', 'mistakes': '把系数当下标', 'tips': '先金属后非金属'})
    medium_list = [
        ('HCl 与 Na2CO3 反应生成 NaCl、CO2 和 H2O，配平并判断CO2与Na2CO3计量关系。',
         '2HCl + Na2CO3 → 2NaCl + CO2 + H2O', '1:1'),
        ('NaOH 与 H2SO4 反应生成 Na2SO4 和 H2O，配平并给出水的系数。',
         '2NaOH + H2SO4 → Na2SO4 + 2H2O', '2'),
        ('CaCO3 与 HCl 反应生成 CaCl2、CO2、H2O，配平并给出HCl的系数。',
         'CaCO3 + 2HCl → CaCl2 + CO2 + H2O', '2'),
        ('Fe2O3 与 H2 反应生成 Fe 和 H2O，配平并给出H2的系数。',
         'Fe2O3 + 3H2 → 2Fe + 3H2O', '3'),
        ('CuO 与 H2 反应生成 Cu 和 H2O，配平并给出H2的系数。',
         'CuO + H2 → Cu + H2O', '1'),
        ('Al 与 HCl 反应生成 AlCl3 与 H2，配平并给出HCl的系数。',
         '2Al + 6HCl → 2AlCl3 + 3H2', '6'),
        ('Zn 与 HCl 反应生成 ZnCl2 与 H2，配平并给出Zn的系数。',
         'Zn + 2HCl → ZnCl2 + H2', '1'),
        ('Na2CO3 与 HNO3 反应生成 NaNO3、CO2 和 H2O，配平并给出HNO3的系数。',
         'Na2CO3 + 2HNO3 → 2NaNO3 + CO2 + H2O', '2'),
        ('Ca(OH)2 与 H2SO4 反应生成 CaSO4 和 H2O，配平并给出水的系数。',
         'Ca(OH)2 + H2SO4 → CaSO4 + 2H2O', '2'),
    ]
    for i,(stem,balanced,extra) in enumerate(medium_list, start=1):
        # 构造若干干扰项（不再尝试将 extra 转为整数）
        options_json, ans = make_choice([f'{balanced}；{extra}', f'{balanced}；关系不正确', balanced, balanced.replace('2','')], 0)
        rows.append({'question_id': f'CHEM_L4_EQ_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
                     'kp': '酸碱中和/分解/还原', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
                     'difficulty': 'medium', 'score': 8, 'etime': 7,
                     'steps': '先配平，再读出系数或等量关系', 'keys': '计量关系', 'mistakes': '忽略多原子团守恒', 'tips': '优先保留多原子团'})
    hard_list = [
        ('完全燃烧CH4与C2H6的混合气，产物为CO2和H2O，写出配平总反应并说明氧气消耗比。',
         '2CH4 + 2C2H6 + 14O2 → 6CO2 + 10H2O', 'O2:混合气≈14:4'),
        ('完全燃烧C3H8与C2H6的混合气，配平并给出每1物质的量混合气所需O2物质的量。',
         'C3H8 + C2H6 + 11O2 → 5CO2 + 7H2O', '≈5.5'),
        ('完全燃烧CH4与C3H8混合气，配平并给出O2与混合气物质的量比。',
         'CH4 + C3H8 + 9O2 → 4CO2 + 6H2O', '≈4.5'),
        ('完全燃烧C2H4与C2H6混合气，配平并给出O2与混合气物质的量比。',
         'C2H4 + C2H6 + 7O2 → 4CO2 + 5H2O', '≈3.5'),
        ('完全燃烧C4H10与CH4混合气，配平并给出O2与混合气比。',
         'C4H10 + CH4 + 9O2 → 5CO2 + 7H2O', '≈4.5'),
        ('完全燃烧C2H2与C2H6混合气，配平并给出O2与混合气比。',
         '2C2H2 + C2H6 + 7O2 → 6CO2 + 6H2O', '≈3.5'),
        ('完全燃烧C3H8与C2H4混合气，配平并给出O2与混合气比。',
         'C3H8 + C2H4 + 10O2 → 5CO2 + 6H2O', '≈5.0'),
        ('完全燃烧C2H6与C2H6（两份）混合气，配平并给出O2与混合气比。',
         '2C2H6 + O2 → 4CO2 + 6H2O', '≈3.5'),
        ('完全燃烧C3H6与C2H6混合气，配平并给出O2与混合气比。',
         'C3H6 + C2H6 + 9O2 → 5CO2 + 6H2O', '≈4.5'),
        ('完全燃烧C2H4与CH4混合气，配平并给出O2与混合气比。',
         'C2H4 + CH4 + 6O2 → 3CO2 + 4H2O', '≈3.0'),
    ]
    for i,(stem,balanced,ratio) in enumerate(hard_list, start=1):
        options_json, ans = make_choice([f'{balanced}；O2:混合气{ratio}', f'{balanced}；O2更少', balanced, balanced.replace('O2','O')], 0)
        rows.append({'question_id': f'CHEM_L4_EQ_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
                     'kp': '燃烧/计量', 'qtype': '选择题', 'content': stem, 'options': options_json, 'answer': ans,
                     'difficulty': 'hard', 'score': 10, 'etime': 9,
                     'steps': '分别写出各烃耗氧量，按整数配平后求比', 'keys': '耗氧/配平', 'mistakes': '忽略氢元素水的生成', 'tips': '先写单个反应耗氧'})
    return rows

def main():
    conn = sqlite3.connect(DB_PATH)
    ensure_tables(conn)
    rows = build_math_pythagoras() + build_physics_motion() + build_chem_equation()
    insert_batch(conn, rows)
    conn.close()
    print(f'✅ 已写入题目 {len(rows)} 条（八上核心三章，每章各难度10题）')

if __name__ == '__main__':
    main()




