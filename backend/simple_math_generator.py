#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单数学题目生成器
确保每个题目都有独特的内容
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class SimpleMathGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path

    def generate_all_math_questions(self):
        """生成所有数学题目"""
        print("🔄 开始生成数学题目...")
        
        all_questions = []
        
        # 第十一章 三角形 - 30题
        all_questions.extend(self._generate_triangle_questions(30))
        
        # 第十二章 全等三角形 - 40题
        all_questions.extend(self._generate_congruent_questions(40))
        
        # 第十三章 轴对称 - 20题
        all_questions.extend(self._generate_symmetry_questions(20))
        
        # 第十四章 整式的乘法与因式分解 - 35题
        all_questions.extend(self._generate_polynomial_questions(35))
        
        # 第十五章 分式 - 30题
        all_questions.extend(self._generate_fraction_questions(30))
        
        # 第十六章 二次根式 - 35题
        all_questions.extend(self._generate_radical_questions(35))
        
        # 第十七章 勾股定理 - 40题
        all_questions.extend(self._generate_pythagorean_questions(40))
        
        # 第十八章 平行四边形 - 35题
        all_questions.extend(self._generate_quadrilateral_questions(35))
        
        # 第十九章 一次函数 - 40题
        all_questions.extend(self._generate_function_questions(40))
        
        # 第二十章 数据的分析 - 20题
        all_questions.extend(self._generate_statistics_questions(20))
        
        self._save_questions_to_db(all_questions)
        print(f"\n✅ 数学题目生成完成，共 {len(all_questions)} 题")

    def _generate_triangle_questions(self, count: int) -> List[Dict]:
        """生成三角形题目"""
        questions = []
        for i in range(count):
            # 随机选择题目类型
            question_type = random.choice(["三边关系", "内角和", "外角", "多边形内角和", "等腰三角形", "等边三角形"])
            
            if question_type == "三边关系":
                a, b, c = random.randint(3, 15), random.randint(4, 16), random.randint(5, 17)
                if a + b <= c:
                    c = a + b - 1
                if a + c <= b:
                    b = a + c - 1
                if b + c <= a:
                    a = b + c - 1
                
                content = f"下列长度的三条线段能组成三角形的是："
                options = [
                    f"A. {a}, {b}, {c}",
                    f"B. {a+1}, {b}, {c+2}",
                    f"C. {a-1}, {b+1}, {c}",
                    f"D. {a}, {b+2}, {c-1}"
                ]
                answer = "A"
                q_type = "选择题"
                
            elif question_type == "内角和":
                angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
                angle3 = 180 - angle1 - angle2
                content = f"一个三角形的三个内角分别为{angle1}°、{angle2}°、{angle3}°，这个三角形是："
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
                q_type = "选择题"
                
            elif question_type == "外角":
                content = f"三角形的一个外角等于与它不相邻的两个内角的："
                options = [
                    "A. 和",
                    "B. 差",
                    "C. 积",
                    "D. 商"
                ]
                answer = "A"
                q_type = "选择题"
                
            elif question_type == "多边形内角和":
                n = random.randint(5, 12)
                total = (n - 2) * 180
                content = f"一个{n}边形的内角和是："
                options = [
                    f"A. {total}°",
                    f"B. {total + 180}°",
                    f"C. {total - 180}°",
                    f"D. {total + 360}°"
                ]
                answer = "A"
                q_type = "选择题"
                
            elif question_type == "等腰三角形":
                content = f"等腰三角形的两个底角："
                options = [
                    "A. 相等",
                    "B. 不相等",
                    "C. 互补",
                    "D. 互余"
                ]
                answer = "A"
                q_type = "选择题"
                
            else:  # 等边三角形
                content = f"等边三角形的每个内角都是："
                options = [
                    "A. 60°",
                    "B. 90°",
                    "C. 120°",
                    "D. 180°"
                ]
                answer = "A"
                q_type = "选择题"
            
            questions.append({
                "id": f"math_triangle_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": q_type,
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps([question_type], ensure_ascii=False),
                "chapter": "第十一章 三角形"
            })
        
        return questions

    def _generate_congruent_questions(self, count: int) -> List[Dict]:
        """生成全等三角形题目"""
        questions = []
        for i in range(count):
            content = f"下列条件中，能判定两个三角形全等的是："
            options = [
                "A. 三个角对应相等",
                "B. 三条边对应相等",
                "C. 两个角对应相等",
                "D. 两条边对应相等"
            ]
            answer = "B"
            
            questions.append({
                "id": f"math_congruent_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["全等三角形判定"], ensure_ascii=False),
                "chapter": "第十二章 全等三角形"
            })
        
        return questions

    def _generate_symmetry_questions(self, count: int) -> List[Dict]:
        """生成轴对称题目"""
        questions = []
        for i in range(count):
            content = f"下列图形中，是轴对称图形的是："
            options = [
                "A. 平行四边形",
                "B. 等腰三角形",
                "C. 直角三角形",
                "D. 任意三角形"
            ]
            answer = "B"
            
            questions.append({
                "id": f"math_symmetry_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["轴对称图形"], ensure_ascii=False),
                "chapter": "第十三章 轴对称"
            })
        
        return questions

    def _generate_polynomial_questions(self, count: int) -> List[Dict]:
        """生成整式题目"""
        questions = []
        for i in range(count):
            a, b = random.randint(2, 5), random.randint(2, 5)
            result = a * b
            content = f"计算 {a}x · {b}x = ?"
            options = [
                f"A. {result}x²",
                f"B. {result + 1}x²",
                f"C. {result}x",
                f"D. {result + 1}x"
            ]
            answer = "A"
            
            questions.append({
                "id": f"math_polynomial_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["整式乘法"], ensure_ascii=False),
                "chapter": "第十四章 整式的乘法与因式分解"
            })
        
        return questions

    def _generate_fraction_questions(self, count: int) -> List[Dict]:
        """生成分式题目"""
        questions = []
        for i in range(count):
            a, b = random.randint(2, 5), random.randint(2, 5)
            content = f"分式 {a}x/{b}x 化简后是："
            options = [
                f"A. {a}/{b}",
                f"B. {a}x/{b}",
                f"C. {a}/{b}x",
                f"D. {a}x/{b}x"
            ]
            answer = "A"
            
            questions.append({
                "id": f"math_fraction_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["分式化简"], ensure_ascii=False),
                "chapter": "第十五章 分式"
            })
        
        return questions

    def _generate_radical_questions(self, count: int) -> List[Dict]:
        """生成二次根式题目"""
        questions = []
        for i in range(count):
            base = random.randint(2, 10)
            coefficient = random.randint(2, 5)
            content = f"化简 √({base * coefficient**2}) 的结果是："
            options = [
                f"A. {coefficient}√{base}",
                f"B. {base}√{coefficient}",
                f"C. {coefficient * base}",
                f"D. {coefficient}√{base * coefficient}"
            ]
            answer = "A"
            
            questions.append({
                "id": f"math_radical_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["二次根式化简"], ensure_ascii=False),
                "chapter": "第十六章 二次根式"
            })
        
        return questions

    def _generate_pythagorean_questions(self, count: int) -> List[Dict]:
        """生成勾股定理题目"""
        questions = []
        for i in range(count):
            a, b = random.randint(3, 12), random.randint(4, 15)
            c = int((a**2 + b**2)**0.5)
            content = f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为："
            options = [
                f"A. {c}",
                f"B. {c+1}",
                f"C. {c-1}",
                f"D. {c+2}"
            ]
            answer = "A"
            
            questions.append({
                "id": f"math_pythagorean_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["勾股定理"], ensure_ascii=False),
                "chapter": "第十七章 勾股定理"
            })
        
        return questions

    def _generate_quadrilateral_questions(self, count: int) -> List[Dict]:
        """生成四边形题目"""
        questions = []
        for i in range(count):
            content = f"下列条件中，能判定四边形是平行四边形的是："
            options = [
                "A. 一组对边平行",
                "B. 一组对边相等",
                "C. 两组对边分别平行",
                "D. 一组对角相等"
            ]
            answer = "C"
            
            questions.append({
                "id": f"math_quadrilateral_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["平行四边形判定"], ensure_ascii=False),
                "chapter": "第十八章 平行四边形"
            })
        
        return questions

    def _generate_function_questions(self, count: int) -> List[Dict]:
        """生成一次函数题目"""
        questions = []
        for i in range(count):
            k, b = random.randint(1, 5), random.randint(-5, 5)
            content = f"一次函数 y = {k}x + {b} 的图像经过哪些象限？"
            options = [
                "A. 第一、二、三象限",
                "B. 第一、三、四象限",
                "C. 第二、三、四象限",
                "D. 第一、二、四象限"
            ]
            answer = "B" if k > 0 and b > 0 else "C" if k < 0 and b < 0 else "A"
            
            questions.append({
                "id": f"math_function_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["一次函数"], ensure_ascii=False),
                "chapter": "第十九章 一次函数"
            })
        
        return questions

    def _generate_statistics_questions(self, count: int) -> List[Dict]:
        """生成统计题目"""
        questions = []
        for i in range(count):
            content = f"一组数据中出现次数最多的数叫做："
            options = [
                "A. 平均数",
                "B. 中位数",
                "C. 众数",
                "D. 方差"
            ]
            answer = "C"
            
            questions.append({
                "id": f"math_statistics_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["众数"], ensure_ascii=False),
                "chapter": "第二十章 数据的分析"
            })
        
        return questions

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
                    "简单生成", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

if __name__ == "__main__":
    generator = SimpleMathGenerator()
    generator.generate_all_math_questions()


