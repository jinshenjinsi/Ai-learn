#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
改进的数学题目生成器
生成更多样化、不重复的数学题目
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class ImprovedMathGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path
        
        # 数学章节结构
        self.chapters = {
            "第十一章 三角形": {
                "知识点": ["三角形三边关系", "三角形内角和", "三角形外角", "多边形内角和", "等腰三角形", "等边三角形"],
                "题量": 30
            },
            "第十二章 全等三角形": {
                "知识点": ["全等三角形判定", "全等三角形性质", "角平分线", "线段垂直平分线", "等腰三角形判定"],
                "题量": 40
            },
            "第十三章 轴对称": {
                "知识点": ["轴对称图形", "等腰三角形", "等边三角形", "最短路径", "垂直平分线"],
                "题量": 20
            },
            "第十四章 整式的乘法与因式分解": {
                "知识点": ["幂的运算", "整式乘法", "乘法公式", "因式分解", "完全平方公式"],
                "题量": 35
            },
            "第十五章 分式": {
                "知识点": ["分式概念", "分式运算", "分式方程", "分式化简", "分式求值"],
                "题量": 30
            },
            "第十六章 二次根式": {
                "知识点": ["二次根式概念", "二次根式运算", "二次根式化简", "二次根式求值"],
                "题量": 35
            },
            "第十七章 勾股定理": {
                "知识点": ["勾股定理", "勾股定理逆定理", "勾股数", "勾股定理应用"],
                "题量": 40
            },
            "第十八章 平行四边形": {
                "知识点": ["平行四边形性质", "平行四边形判定", "矩形", "菱形", "正方形"],
                "题量": 35
            },
            "第十九章 一次函数": {
                "知识点": ["函数概念", "一次函数", "一次函数图像", "一次函数性质", "一次函数应用"],
                "题量": 40
            },
            "第二十章 数据的分析": {
                "知识点": ["平均数", "中位数", "众数", "方差", "标准差"],
                "题量": 20
            }
        }

    def generate_all_math_questions(self):
        """生成所有数学题目"""
        print("🔄 开始生成改进的数学题目...")
        
        all_questions = []
        for chapter, info in self.chapters.items():
            print(f"  📖 {chapter} - 目标题量: {info['题量']}")
            questions = self._generate_chapter_questions(chapter, info)
            all_questions.extend(questions)
            print(f"    ✅ 生成 {len(questions)} 题")
        
        self._save_questions_to_db(all_questions)
        print(f"\n✅ 数学题目生成完成，共 {len(all_questions)} 题")

    def _generate_chapter_questions(self, chapter: str, info: Dict) -> List[Dict]:
        """生成指定章节的题目"""
        questions = []
        knowledge_points = info["知识点"]
        target_count = info["题量"]
        
        for i in range(target_count):
            # 随机选择知识点和题型
            knowledge_point = random.choice(knowledge_points)
            question_type = random.choice(["选择题", "填空题", "计算题", "证明题"])
            difficulty = random.choice(["easy", "medium", "hard"])
            
            # 生成题目
            question = self._create_question(chapter, knowledge_point, question_type, difficulty, i)
            questions.append(question)
        
        return questions

    def _create_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建题目"""
        if "三角形三边关系" in knowledge_point:
            return self._create_triangle_side_question(chapter, question_type, difficulty, index)
        elif "三角形内角和" in knowledge_point:
            return self._create_triangle_angle_question(chapter, question_type, difficulty, index)
        elif "三角形外角" in knowledge_point:
            return self._create_triangle_exterior_angle_question(chapter, question_type, difficulty, index)
        elif "多边形内角和" in knowledge_point:
            return self._create_polygon_angle_question(chapter, question_type, difficulty, index)
        elif "等腰三角形" in knowledge_point:
            return self._create_isosceles_triangle_question(chapter, question_type, difficulty, index)
        elif "等边三角形" in knowledge_point:
            return self._create_equilateral_triangle_question(chapter, question_type, difficulty, index)
        elif "全等三角形" in knowledge_point:
            return self._create_congruent_triangle_question(chapter, question_type, difficulty, index)
        elif "轴对称" in knowledge_point:
            return self._create_axis_symmetry_question(chapter, question_type, difficulty, index)
        elif "整式乘法" in knowledge_point or "乘法公式" in knowledge_point:
            return self._create_polynomial_question(chapter, question_type, difficulty, index)
        elif "因式分解" in knowledge_point:
            return self._create_factorization_question(chapter, question_type, difficulty, index)
        elif "分式" in knowledge_point:
            return self._create_fraction_question(chapter, question_type, difficulty, index)
        elif "二次根式" in knowledge_point:
            return self._create_radical_question(chapter, question_type, difficulty, index)
        elif "勾股定理" in knowledge_point:
            return self._create_pythagorean_question(chapter, question_type, difficulty, index)
        elif "平行四边形" in knowledge_point or "矩形" in knowledge_point or "菱形" in knowledge_point:
            return self._create_quadrilateral_question(chapter, question_type, difficulty, index)
        elif "一次函数" in knowledge_point or "函数" in knowledge_point:
            return self._create_function_question(chapter, question_type, difficulty, index)
        elif "平均数" in knowledge_point or "中位数" in knowledge_point or "众数" in knowledge_point:
            return self._create_statistics_question(chapter, question_type, difficulty, index)
        else:
            return self._create_generic_question(chapter, knowledge_point, question_type, difficulty, index)

    def _create_triangle_side_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建三角形三边关系题目"""
        if question_type == "选择题":
            # 生成不同的三边组合
            a, b, c = random.randint(3, 8), random.randint(4, 9), random.randint(5, 10)
            # 确保能组成三角形
            if a + b <= c:
                c = a + b - 1
            if a + c <= b:
                b = a + c - 1
            if b + c <= a:
                a = b + c - 1
            
            wrong_options = [
                f"{a+1}, {b}, {c+2}",
                f"{a-1}, {b+1}, {c}",
                f"{a}, {b+2}, {c-1}"
            ]
            random.shuffle(wrong_options)
            
            return {
                "id": f"math_triangle_side_{index}_{random.randint(1000, 9999)}",
                "content": f"下列长度的三条线段能组成三角形的是：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {a}, {b}, {c}",
                    f"B. {wrong_options[0]}",
                    f"C. {wrong_options[1]}",
                    f"D. {wrong_options[2]}"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形三边关系"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_triangle_side_{index}_{random.randint(1000, 9999)}",
                "content": f"三角形的两边之和_____第三边。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "大于",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形三边关系"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_triangle_angle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建三角形内角和题目"""
        if question_type == "选择题":
            angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
            angle3 = 180 - angle1 - angle2
            
            return {
                "id": f"math_triangle_angle_{index}_{random.randint(1000, 9999)}",
                "content": f"一个三角形的三个内角分别为{angle1}°、{angle2}°、{angle3}°，这个三角形是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 锐角三角形",
                    "B. 直角三角形", 
                    "C. 钝角三角形",
                    "D. 等腰三角形"
                ], ensure_ascii=False),
                "answer": "A" if max(angle1, angle2, angle3) < 90 else "B" if max(angle1, angle2, angle3) == 90 else "C",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形内角和"], ensure_ascii=False),
                "chapter": chapter
            }
        elif question_type == "计算题":
            angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
            angle3 = 180 - angle1 - angle2
            
            return {
                "id": f"math_triangle_angle_{index}_{random.randint(1000, 9999)}",
                "content": f"已知三角形的两个内角分别为{angle1}°和{angle2}°，求第三个内角的度数。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"{angle3}°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形内角和"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_triangle_angle_{index}_{random.randint(1000, 9999)}",
                "content": f"三角形的内角和等于_____度。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "180",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形内角和"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_triangle_exterior_angle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建三角形外角题目"""
        if question_type == "选择题":
            return {
                "id": f"math_triangle_exterior_{index}_{random.randint(1000, 9999)}",
                "content": f"三角形的一个外角等于与它不相邻的两个内角的：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 和",
                    "B. 差",
                    "C. 积",
                    "D. 商"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形外角"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_triangle_exterior_{index}_{random.randint(1000, 9999)}",
                "content": f"三角形的一个外角等于与它不相邻的两个内角的_____。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "和",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["三角形外角"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_polygon_angle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建多边形内角和题目"""
        if question_type == "选择题":
            n = random.randint(5, 10)
            total = (n - 2) * 180
            
            return {
                "id": f"math_polygon_{index}_{random.randint(1000, 9999)}",
                "content": f"一个{n}边形的内角和是：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {total}°",
                    f"B. {total + 180}°",
                    f"C. {total - 180}°",
                    f"D. {total + 360}°"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["多边形内角和"], ensure_ascii=False),
                "chapter": chapter
            }
        elif question_type == "计算题":
            n = random.randint(5, 10)
            total = (n - 2) * 180
            
            return {
                "id": f"math_polygon_{index}_{random.randint(1000, 9999)}",
                "content": f"计算{n}边形的内角和。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"{total}°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["多边形内角和"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_polygon_{index}_{random.randint(1000, 9999)}",
                "content": f"n边形的内角和公式是_____。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "(n-2)×180°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["多边形内角和"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_isosceles_triangle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建等腰三角形题目"""
        if question_type == "选择题":
            return {
                "id": f"math_isosceles_{index}_{random.randint(1000, 9999)}",
                "content": f"等腰三角形的两个底角：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 相等",
                    "B. 不相等",
                    "C. 互补",
                    "D. 互余"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["等腰三角形"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_isosceles_{index}_{random.randint(1000, 9999)}",
                "content": f"等腰三角形的性质有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "两底角相等，两腰相等",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["等腰三角形"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_equilateral_triangle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建等边三角形题目"""
        if question_type == "选择题":
            return {
                "id": f"math_equilateral_{index}_{random.randint(1000, 9999)}",
                "content": f"等边三角形的每个内角都是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 60°",
                    "B. 90°",
                    "C. 120°",
                    "D. 180°"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["等边三角形"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_equilateral_{index}_{random.randint(1000, 9999)}",
                "content": f"等边三角形的性质有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "三边相等，三个内角都是60°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["等边三角形"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_congruent_triangle_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建全等三角形题目"""
        if question_type == "选择题":
            return {
                "id": f"math_congruent_{index}_{random.randint(1000, 9999)}",
                "content": f"下列条件中，能判定两个三角形全等的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 三个角对应相等",
                    "B. 三条边对应相等",
                    "C. 两个角对应相等",
                    "D. 两条边对应相等"
                ], ensure_ascii=False),
                "answer": "B",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["全等三角形判定"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_congruent_{index}_{random.randint(1000, 9999)}",
                "content": f"全等三角形的判定方法有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "SSS、SAS、ASA、AAS、HL",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["全等三角形判定"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_axis_symmetry_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建轴对称题目"""
        if question_type == "选择题":
            return {
                "id": f"math_axis_{index}_{random.randint(1000, 9999)}",
                "content": f"下列图形中，是轴对称图形的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 平行四边形",
                    "B. 等腰三角形",
                    "C. 直角三角形",
                    "D. 任意三角形"
                ], ensure_ascii=False),
                "answer": "B",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["轴对称图形"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_axis_{index}_{random.randint(1000, 9999)}",
                "content": f"轴对称图形的性质是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "图形沿对称轴折叠后两部分完全重合",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["轴对称图形"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_polynomial_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建整式乘法题目"""
        if question_type == "选择题":
            a, b = random.randint(2, 5), random.randint(2, 5)
            result = a * b
            
            return {
                "id": f"math_poly_{index}_{random.randint(1000, 9999)}",
                "content": f"计算 {a}x · {b}x = ?",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {result}x²",
                    f"B. {result + 1}x²",
                    f"C. {result}x",
                    f"D. {result + 1}x"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["整式乘法"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_poly_{index}_{random.randint(1000, 9999)}",
                "content": f"计算：(x + 2)(x + 3) = ?",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "x² + 5x + 6",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["整式乘法"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_factorization_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建因式分解题目"""
        if question_type == "选择题":
            return {
                "id": f"math_factor_{index}_{random.randint(1000, 9999)}",
                "content": f"因式分解 x² - 4 = ?",
                "type": "选择题",
                "options": json.dumps([
                    "A. (x + 2)(x - 2)",
                    "B. (x + 4)(x - 4)",
                    "C. (x + 2)²",
                    "D. (x - 2)²"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["因式分解"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_factor_{index}_{random.randint(1000, 9999)}",
                "content": f"因式分解：x² + 6x + 9 = ?",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "(x + 3)²",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["因式分解"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_fraction_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建分式题目"""
        if question_type == "选择题":
            a, b = random.randint(2, 5), random.randint(2, 5)
            
            return {
                "id": f"math_fraction_{index}_{random.randint(1000, 9999)}",
                "content": f"分式 {a}x/{b}x 化简后是：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {a}/{b}",
                    f"B. {a}x/{b}",
                    f"C. {a}/{b}x",
                    f"D. {a}x/{b}x"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["分式化简"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_fraction_{index}_{random.randint(1000, 9999)}",
                "content": f"分式的基本性质是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "分式的分子和分母同时乘以或除以同一个不为零的整式，分式的值不变",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["分式性质"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_radical_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建二次根式题目"""
        base = random.randint(2, 10)
        
        if question_type == "选择题":
            coefficient = random.randint(2, 5)
            
            return {
                "id": f"math_radical_{index}_{random.randint(1000, 9999)}",
                "content": f"化简 √({base * coefficient**2}) 的结果是：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {coefficient}√{base}",
                    f"B. {base}√{coefficient}",
                    f"C. {coefficient * base}",
                    f"D. {coefficient}√{base * coefficient}"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["二次根式化简"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_radical_{index}_{random.randint(1000, 9999)}",
                "content": f"计算：√{base} + √{base} = ?",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"2√{base}",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["二次根式运算"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_pythagorean_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建勾股定理题目"""
        if question_type == "选择题":
            a, b = random.randint(3, 12), random.randint(4, 15)
            c = int((a**2 + b**2)**0.5)
            wrong_answers = [c+1, c-1, c+2]
            random.shuffle(wrong_answers)
            
            return {
                "id": f"math_pythagorean_{index}_{random.randint(1000, 9999)}",
                "content": f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {c}",
                    f"B. {wrong_answers[0]}",
                    f"C. {wrong_answers[1]}",
                    f"D. {wrong_answers[2]}"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["勾股定理"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_pythagorean_{index}_{random.randint(1000, 9999)}",
                "content": f"勾股定理的内容是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "在直角三角形中，两直角边的平方和等于斜边的平方",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["勾股定理"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_quadrilateral_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建四边形题目"""
        if question_type == "选择题":
            return {
                "id": f"math_quad_{index}_{random.randint(1000, 9999)}",
                "content": f"下列条件中，能判定四边形是平行四边形的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 一组对边平行",
                    "B. 一组对边相等",
                    "C. 两组对边分别平行",
                    "D. 一组对角相等"
                ], ensure_ascii=False),
                "answer": "C",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["平行四边形判定"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_quad_{index}_{random.randint(1000, 9999)}",
                "content": f"平行四边形的性质有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "对边平行且相等，对角相等，对角线互相平分",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["平行四边形性质"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_function_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建一次函数题目"""
        if question_type == "选择题":
            k, b = random.randint(1, 5), random.randint(-5, 5)
            
            return {
                "id": f"math_function_{index}_{random.randint(1000, 9999)}",
                "content": f"一次函数 y = {k}x + {b} 的图像经过哪些象限？",
                "type": "选择题",
                "options": json.dumps([
                    "A. 第一、二、三象限",
                    "B. 第一、三、四象限",
                    "C. 第二、三、四象限",
                    "D. 第一、二、四象限"
                ], ensure_ascii=False),
                "answer": "B" if k > 0 and b > 0 else "C" if k < 0 and b < 0 else "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["一次函数图像"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_function_{index}_{random.randint(1000, 9999)}",
                "content": f"一次函数的一般形式是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "y = kx + b (k ≠ 0)",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["一次函数"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_statistics_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建统计题目"""
        if question_type == "选择题":
            return {
                "id": f"math_stats_{index}_{random.randint(1000, 9999)}",
                "content": f"一组数据中出现次数最多的数叫做：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 平均数",
                    "B. 中位数",
                    "C. 众数",
                    "D. 方差"
                ], ensure_ascii=False),
                "answer": "C",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["众数"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_stats_{index}_{random.randint(1000, 9999)}",
                "content": f"什么是中位数？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "将一组数据按大小顺序排列，位于中间位置的数",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["中位数"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_generic_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建通用题目"""
        return {
            "id": f"math_generic_{index}_{random.randint(1000, 9999)}",
            "content": f"关于{knowledge_point}的{question_type}。",
            "type": question_type,
            "options": json.dumps([], ensure_ascii=False),
            "answer": f"根据{knowledge_point}的相关知识解答",
            "difficulty": difficulty,
            "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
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
                    "改进生成", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

if __name__ == "__main__":
    generator = ImprovedMathGenerator()
    generator.generate_all_math_questions()
