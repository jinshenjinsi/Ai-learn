#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
唯一数学题目生成器
确保每个题目都有独特的内容，绝不重复
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class UniqueMathGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path
        
        # 数学章节结构
        self.chapters = {
            "第十一章 三角形": 30,
            "第十二章 全等三角形": 40,
            "第十三章 轴对称": 20,
            "第十四章 整式的乘法与因式分解": 35,
            "第十五章 分式": 30,
            "第十六章 二次根式": 35,
            "第十七章 勾股定理": 40,
            "第十八章 平行四边形": 35,
            "第十九章 一次函数": 40,
            "第二十章 数据的分析": 20
        }

    def generate_all_math_questions(self):
        """生成所有数学题目"""
        print("🔄 开始生成唯一数学题目...")
        
        all_questions = []
        for chapter, target_count in self.chapters.items():
            print(f"  📖 {chapter} - 目标题量: {target_count}")
            questions = self._generate_chapter_questions(chapter, target_count)
            all_questions.extend(questions)
            print(f"    ✅ 生成 {len(questions)} 题")
        
        self._save_questions_to_db(all_questions)
        print(f"\n✅ 数学题目生成完成，共 {len(all_questions)} 题")

    def _generate_chapter_questions(self, chapter: str, target_count: int) -> List[Dict]:
        """生成指定章节的题目"""
        questions = []
        used_contents = set()  # 用于跟踪已使用的内容
        
        for i in range(target_count):
            # 生成唯一题目
            question = self._create_unique_question(chapter, i, used_contents)
            questions.append(question)
            used_contents.add(question["content"])
        
        return questions

    def _create_unique_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建唯一题目"""
        # 根据章节选择题目类型
        if "三角形" in chapter:
            return self._create_triangle_question(chapter, index, used_contents)
        elif "全等三角形" in chapter:
            return self._create_congruent_question(chapter, index, used_contents)
        elif "轴对称" in chapter:
            return self._create_symmetry_question(chapter, index, used_contents)
        elif "整式" in chapter or "因式分解" in chapter:
            return self._create_polynomial_question(chapter, index, used_contents)
        elif "分式" in chapter:
            return self._create_fraction_question(chapter, index, used_contents)
        elif "二次根式" in chapter:
            return self._create_radical_question(chapter, index, used_contents)
        elif "勾股定理" in chapter:
            return self._create_pythagorean_question(chapter, index, used_contents)
        elif "平行四边形" in chapter:
            return self._create_quadrilateral_question(chapter, index, used_contents)
        elif "一次函数" in chapter:
            return self._create_function_question(chapter, index, used_contents)
        elif "数据分析" in chapter:
            return self._create_statistics_question(chapter, index, used_contents)
        else:
            return self._create_generic_question(chapter, index, used_contents)

    def _create_triangle_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建三角形题目"""
        question_types = [
            "三角形三边关系", "三角形内角和", "三角形外角", 
            "多边形内角和", "等腰三角形", "等边三角形"
        ]
        
        question_type = random.choice(question_types)
        
        if question_type == "三角形三边关系":
            return self._create_triangle_side_question(chapter, index, used_contents)
        elif question_type == "三角形内角和":
            return self._create_triangle_angle_question(chapter, index, used_contents)
        elif question_type == "三角形外角":
            return self._create_triangle_exterior_question(chapter, index, used_contents)
        elif question_type == "多边形内角和":
            return self._create_polygon_question(chapter, index, used_contents)
        elif question_type == "等腰三角形":
            return self._create_isosceles_question(chapter, index, used_contents)
        else:  # 等边三角形
            return self._create_equilateral_question(chapter, index, used_contents)

    def _create_triangle_side_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建三角形三边关系题目"""
        # 生成不同的数值组合
        a = random.randint(3, 15)
        b = random.randint(4, 16)
        c = random.randint(5, 17)
        
        # 确保能组成三角形
        if a + b <= c:
            c = a + b - 1
        if a + c <= b:
            b = a + c - 1
        if b + c <= a:
            a = b + c - 1
        
        # 生成不同的题目内容
        templates = [
            f"下列长度的三条线段能组成三角形的是：",
            f"判断：长度为{a}、{b}、{c}的三条线段能否组成三角形？",
            f"已知三角形的两边长分别为{a}和{b}，第三边的长度范围是：",
            f"三角形三边关系定理的内容是什么？",
            f"三角形的两边之和_____第三边。"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "大于"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            wrong_options = [
                f"{a+1}, {b}, {c+2}",
                f"{a-1}, {b+1}, {c}",
                f"{a}, {b+2}, {c-1}"
            ]
            random.shuffle(wrong_options)
            options = [
                f"A. {a}, {b}, {c}",
                f"B. {wrong_options[0]}",
                f"C. {wrong_options[1]}",
                f"D. {wrong_options[2]}"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "三角形任意两边之和大于第三边"
        
        return {
            "id": f"math_triangle_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["三角形三边关系"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_triangle_angle_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建三角形内角和题目"""
        angle1 = random.randint(30, 80)
        angle2 = random.randint(30, 80)
        angle3 = 180 - angle1 - angle2
        
        templates = [
            f"三角形的内角和等于_____度。",
            f"已知三角形的两个内角分别为{angle1}°和{angle2}°，求第三个内角的度数。",
            f"一个三角形的三个内角分别为{angle1}°、{angle2}°、{angle3}°，这个三角形是：",
            f"计算：三角形内角和公式是什么？",
            f"证明：三角形内角和等于180°。"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "180"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 锐角三角形",
                "B. 直角三角形",
                "C. 钝角三角形",
                "D. 等腰三角形"
            ]
            if max(angle1, angle2, angle3) < 90:
                answer = "A"
            elif max(angle1, angle2, angle3) == 90:
                answer = "B"
            else:
                answer = "C"
        else:
            question_type = "简答题"
            options = []
            answer = "180°"
        
        return {
            "id": f"math_triangle_angle_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["三角形内角和"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_triangle_exterior_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建三角形外角题目"""
        angle = random.randint(30, 80)
        
        templates = [
            f"三角形的一个外角等于与它不相邻的两个内角的：",
            f"三角形的一个外角等于与它不相邻的两个内角的_____。",
            f"已知三角形的一个内角为{angle}°，求其相邻外角的度数。",
            f"三角形外角定理的内容是什么？",
            f"计算：三角形外角与内角的关系。"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "和"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 和",
                "B. 差",
                "C. 积",
                "D. 商"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "三角形的一个外角等于与它不相邻的两个内角的和"
        
        return {
            "id": f"math_triangle_exterior_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["三角形外角"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_polygon_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建多边形内角和题目"""
        n = random.randint(5, 12)
        total = (n - 2) * 180
        
        templates = [
            f"n边形的内角和公式是_____。",
            f"一个{n}边形的内角和是：",
            f"计算{n}边形的内角和。",
            f"已知多边形内角和为{total}°，求这个多边形的边数。",
            f"多边形内角和公式的推导过程。"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "(n-2)×180°"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                f"A. {total}°",
                f"B. {total + 180}°",
                f"C. {total - 180}°",
                f"D. {total + 360}°"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = f"{total}°"
        
        return {
            "id": f"math_polygon_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["多边形内角和"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_isosceles_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建等腰三角形题目"""
        angle = random.randint(30, 80)
        
        templates = [
            f"等腰三角形的两个底角：",
            f"等腰三角形的性质有哪些？",
            f"已知等腰三角形的顶角为{angle}°，求底角的度数。",
            f"等腰三角形的判定方法有哪些？",
            f"等腰三角形的高、中线、角平分线有什么特点？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "相等"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 相等",
                "B. 不相等",
                "C. 互补",
                "D. 互余"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "两底角相等，两腰相等"
        
        return {
            "id": f"math_isosceles_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["等腰三角形"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_equilateral_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建等边三角形题目"""
        templates = [
            f"等边三角形的每个内角都是：",
            f"等边三角形的性质有哪些？",
            f"等边三角形与等腰三角形的关系是什么？",
            f"等边三角形的判定条件有哪些？",
            f"等边三角形的对称轴有几条？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "60°"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 60°",
                "B. 90°",
                "C. 120°",
                "D. 180°"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "三边相等，三个内角都是60°"
        
        return {
            "id": f"math_equilateral_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["等边三角形"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_congruent_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建全等三角形题目"""
        templates = [
            f"下列条件中，能判定两个三角形全等的是：",
            f"全等三角形的判定方法有哪些？",
            f"SSS判定定理的内容是什么？",
            f"SAS判定定理的条件是什么？",
            f"ASA判定定理适用于什么情况？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "SSS、SAS、ASA、AAS、HL"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 三个角对应相等",
                "B. 三条边对应相等",
                "C. 两个角对应相等",
                "D. 两条边对应相等"
            ]
            answer = "B"
        else:
            question_type = "简答题"
            options = []
            answer = "SSS、SAS、ASA、AAS、HL"
        
        return {
            "id": f"math_congruent_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["全等三角形判定"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_symmetry_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建轴对称题目"""
        templates = [
            f"下列图形中，是轴对称图形的是：",
            f"轴对称图形的性质是什么？",
            f"等腰三角形有几条对称轴？",
            f"等边三角形有几条对称轴？",
            f"轴对称图形的判定方法有哪些？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "图形沿对称轴折叠后两部分完全重合"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 平行四边形",
                "B. 等腰三角形",
                "C. 直角三角形",
                "D. 任意三角形"
            ]
            answer = "B"
        else:
            question_type = "简答题"
            options = []
            answer = "图形沿对称轴折叠后两部分完全重合"
        
        return {
            "id": f"math_symmetry_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["轴对称图形"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_polynomial_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建整式题目"""
        a, b = random.randint(2, 5), random.randint(2, 5)
        result = a * b
        
        templates = [
            f"计算 {a}x · {b}x = ?",
            f"计算：(x + 2)(x + 3) = ?",
            f"因式分解 x² - 4 = ?",
            f"因式分解：x² + 6x + 9 = ?",
            f"整式乘法的运算法则是什么？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = f"{result}x²"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                f"A. {result}x²",
                f"B. {result + 1}x²",
                f"C. {result}x",
                f"D. {result + 1}x"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "x² + 5x + 6"
        
        return {
            "id": f"math_polynomial_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["整式乘法"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_fraction_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建分式题目"""
        a, b = random.randint(2, 5), random.randint(2, 5)
        
        templates = [
            f"分式 {a}x/{b}x 化简后是：",
            f"分式的基本性质是什么？",
            f"分式运算的法则有哪些？",
            f"分式方程的解是什么？",
            f"分式化简的方法有哪些？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = f"{a}/{b}"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                f"A. {a}/{b}",
                f"B. {a}x/{b}",
                f"C. {a}/{b}x",
                f"D. {a}x/{b}x"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "分式的分子和分母同时乘以或除以同一个不为零的整式，分式的值不变"
        
        return {
            "id": f"math_fraction_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["分式化简"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_radical_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建二次根式题目"""
        base = random.randint(2, 10)
        coefficient = random.randint(2, 5)
        
        templates = [
            f"化简 √({base * coefficient**2}) 的结果是：",
            f"计算：√{base} + √{base} = ?",
            f"二次根式的运算法则是什么？",
            f"二次根式化简的方法有哪些？",
            f"二次根式的性质有哪些？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = f"{coefficient}√{base}"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                f"A. {coefficient}√{base}",
                f"B. {base}√{coefficient}",
                f"C. {coefficient * base}",
                f"D. {coefficient}√{base * coefficient}"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = f"2√{base}"
        
        return {
            "id": f"math_radical_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["二次根式化简"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_pythagorean_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建勾股定理题目"""
        a, b = random.randint(3, 12), random.randint(4, 15)
        c = int((a**2 + b**2)**0.5)
        
        templates = [
            f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为：",
            f"勾股定理的内容是什么？",
            f"勾股定理的逆定理是什么？",
            f"勾股定理的应用有哪些？",
            f"勾股数的定义是什么？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = f"{c}"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            wrong_answers = [c+1, c-1, c+2]
            random.shuffle(wrong_answers)
            options = [
                f"A. {c}",
                f"B. {wrong_answers[0]}",
                f"C. {wrong_answers[1]}",
                f"D. {wrong_answers[2]}"
            ]
            answer = "A"
        else:
            question_type = "简答题"
            options = []
            answer = "在直角三角形中，两直角边的平方和等于斜边的平方"
        
        return {
            "id": f"math_pythagorean_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["勾股定理"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_quadrilateral_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建四边形题目"""
        templates = [
            f"下列条件中，能判定四边形是平行四边形的是：",
            f"平行四边形的性质有哪些？",
            f"矩形的性质有哪些？",
            f"菱形的性质有哪些？",
            f"正方形的性质有哪些？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "对边平行且相等，对角相等，对角线互相平分"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 一组对边平行",
                "B. 一组对边相等",
                "C. 两组对边分别平行",
                "D. 一组对角相等"
            ]
            answer = "C"
        else:
            question_type = "简答题"
            options = []
            answer = "对边平行且相等，对角相等，对角线互相平分"
        
        return {
            "id": f"math_quadrilateral_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["平行四边形性质"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_function_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建一次函数题目"""
        k, b = random.randint(1, 5), random.randint(-5, 5)
        
        templates = [
            f"一次函数 y = {k}x + {b} 的图像经过哪些象限？",
            f"一次函数的一般形式是什么？",
            f"一次函数的性质有哪些？",
            f"一次函数的图像有什么特点？",
            f"一次函数的应用有哪些？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "y = kx + b (k ≠ 0)"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 第一、二、三象限",
                "B. 第一、三、四象限",
                "C. 第二、三、四象限",
                "D. 第一、二、四象限"
            ]
            answer = "B" if k > 0 and b > 0 else "C" if k < 0 and b < 0 else "A"
        else:
            question_type = "简答题"
            options = []
            answer = "y = kx + b (k ≠ 0)"
        
        return {
            "id": f"math_function_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["一次函数"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_statistics_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建统计题目"""
        templates = [
            f"一组数据中出现次数最多的数叫做：",
            f"什么是中位数？",
            f"什么是众数？",
            f"什么是平均数？",
            f"什么是方差？"
        ]
        
        content = random.choice(templates)
        while content in used_contents:
            content = random.choice(templates)
        
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = "众数"
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options = [
                "A. 平均数",
                "B. 中位数",
                "C. 众数",
                "D. 方差"
            ]
            answer = "C"
        else:
            question_type = "简答题"
            options = []
            answer = "将一组数据按大小顺序排列，位于中间位置的数"
        
        return {
            "id": f"math_statistics_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps(["众数"], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_generic_question(self, chapter: str, index: int, used_contents: set) -> Dict:
        """创建通用题目"""
        content = f"关于{chapter}的数学题目 {index + 1}。"
        while content in used_contents:
            content = f"关于{chapter}的数学题目 {index + 1}。"
        
        return {
            "id": f"math_generic_{index}_{random.randint(10000, 99999)}",
            "content": content,
            "type": "简答题",
            "options": json.dumps([], ensure_ascii=False),
            "answer": "根据相关数学知识解答",
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps([chapter], ensure_ascii=False),
            "chapter": chapter
        }

    def _save_questions_to_db(self, questions: List[Dict]):
        """保存题目到数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for q in questions:
            try:
                cursor.execute("""
                    INSERT INTO questions (
                        question_id, subject, grade, grade_level, content, 
                        question_type, options, answer, difficulty,
                        knowledge_point, hint, source_paper, chapter
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    q["id"], "数学", "初二", "L4", q["content"],
                    q["type"], q["options"], q["answer"], q["difficulty"],
                    q["knowledge_point"], f"提示：{q['chapter']}相关知识点",
                    "唯一生成", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

if __name__ == "__main__":
    generator = UniqueMathGenerator()
    generator.generate_all_math_questions()


