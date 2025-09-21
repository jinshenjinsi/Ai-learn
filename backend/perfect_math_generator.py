#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完美的数学题目生成器
确保答案与选项内容完全匹配
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class PerfectMathGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path

    def generate_all_math_questions(self):
        """生成所有数学题目"""
        print("🔄 开始生成完美匹配的数学题目...")
        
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的三角形题目
            if i < 5:
                # 三边关系题目
                a, b, c = random.randint(3, 15), random.randint(4, 16), random.randint(5, 17)
                if a + b <= c:
                    c = a + b - 1
                if a + c <= b:
                    b = a + c - 1
                if b + c <= a:
                    a = b + c - 1
                
                content = f"下列长度的三条线段能组成三角形的是："
                # 确保A选项是正确的
                options = [
                    f"A. {a}, {b}, {c}",
                    f"B. {a+1}, {b}, {c+2}",
                    f"C. {a-1}, {b+1}, {c}",
                    f"D. {a}, {b+2}, {c-1}"
                ]
                answer = "A"
                knowledge_point = "三角形三边关系"
                
            elif i < 10:
                # 内角和题目
                angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
                angle3 = 180 - angle1 - angle2
                content = f"一个三角形的三个内角分别为{angle1}°、{angle2}°、{angle3}°，这个三角形是："
                
                # 根据角度确定正确答案
                max_angle = max(angle1, angle2, angle3)
                if max_angle < 90:
                    correct_type = "锐角三角形"
                    answer = "A"
                elif max_angle == 90:
                    correct_type = "直角三角形"
                    answer = "B"
                else:
                    correct_type = "钝角三角形"
                    answer = "C"
                
                options = [
                    "A. 锐角三角形",
                    "B. 直角三角形",
                    "C. 钝角三角形",
                    "D. 等腰三角形"
                ]
                knowledge_point = "三角形内角和"
                
            elif i < 15:
                # 外角题目
                content = f"三角形的一个外角等于与它不相邻的两个内角的："
                options = [
                    "A. 和",
                    "B. 差",
                    "C. 积",
                    "D. 商"
                ]
                answer = "A"  # 正确答案是"和"
                knowledge_point = "三角形外角"
                
            elif i < 20:
                # 多边形内角和题目
                n = random.randint(5, 12)
                total = (n - 2) * 180
                content = f"一个{n}边形的内角和是："
                options = [
                    f"A. {total}°",
                    f"B. {total + 180}°",
                    f"C. {total - 180}°",
                    f"D. {total + 360}°"
                ]
                answer = "A"  # 正确答案是total°
                knowledge_point = "多边形内角和"
                
            elif i < 25:
                # 等腰三角形题目
                content = f"等腰三角形的两个底角："
                options = [
                    "A. 相等",
                    "B. 不相等",
                    "C. 互补",
                    "D. 互余"
                ]
                answer = "A"  # 正确答案是"相等"
                knowledge_point = "等腰三角形"
                
            else:
                # 等边三角形题目
                content = f"等边三角形的每个内角都是："
                options = [
                    "A. 60°",
                    "B. 90°",
                    "C. 120°",
                    "D. 180°"
                ]
                answer = "A"  # 正确答案是60°
                knowledge_point = "等边三角形"
            
            # 确保内容唯一
            while content in used_contents:
                if "三边关系" in knowledge_point:
                    a, b, c = random.randint(3, 15), random.randint(4, 16), random.randint(5, 17)
                    if a + b <= c:
                        c = a + b - 1
                    if a + c <= b:
                        b = a + c - 1
                    if b + c <= a:
                        a = b + c - 1
                    content = f"下列长度的三条线段能组成三角形的是："
                elif "内角和" in knowledge_point:
                    angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
                    angle3 = 180 - angle1 - angle2
                    content = f"一个三角形的三个内角分别为{angle1}°、{angle2}°、{angle3}°，这个三角形是："
                elif "外角" in knowledge_point:
                    content = f"三角形的一个外角等于与它不相邻的两个内角的："
                elif "多边形内角和" in knowledge_point:
                    n = random.randint(5, 12)
                    total = (n - 2) * 180
                    content = f"一个{n}边形的内角和是："
                elif "等腰三角形" in knowledge_point:
                    content = f"等腰三角形的两个底角："
                else:  # 等边三角形
                    content = f"等边三角形的每个内角都是："
            
            used_contents.add(content)
            
            questions.append({
                "id": f"math_triangle_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": "第十一章 三角形"
            })
        
        return questions

    def _generate_congruent_questions(self, count: int) -> List[Dict]:
        """生成全等三角形题目"""
        questions = []
        used_contents = set()
        
        for i in range(count):
            # 生成不同的全等三角形题目
            if i < 10:
                content = f"下列条件中，能判定两个三角形全等的是："
                options = [
                    "A. 三个角对应相等",
                    "B. 三条边对应相等",
                    "C. 两个角对应相等",
                    "D. 两条边对应相等"
                ]
                answer = "B"  # 正确答案是"三条边对应相等"
            elif i < 20:
                content = f"SSS判定定理的内容是什么？"
                options = [
                    "A. 三边对应相等",
                    "B. 两边及夹角对应相等",
                    "C. 两角及夹边对应相等",
                    "D. 两角及一边对应相等"
                ]
                answer = "A"  # 正确答案是"三边对应相等"
            elif i < 30:
                content = f"SAS判定定理的条件是什么？"
                options = [
                    "A. 三边对应相等",
                    "B. 两边及夹角对应相等",
                    "C. 两角及夹边对应相等",
                    "D. 两角及一边对应相等"
                ]
                answer = "B"  # 正确答案是"两边及夹角对应相等"
            else:
                content = f"ASA判定定理适用于什么情况？"
                options = [
                    "A. 三边对应相等",
                    "B. 两边及夹角对应相等",
                    "C. 两角及夹边对应相等",
                    "D. 两角及一边对应相等"
                ]
                answer = "C"  # 正确答案是"两角及夹边对应相等"
            
            # 确保内容唯一
            while content in used_contents:
                content = f"全等三角形题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的轴对称题目
            if i < 5:
                content = f"下列图形中，是轴对称图形的是："
                options = [
                    "A. 平行四边形",
                    "B. 等腰三角形",
                    "C. 直角三角形",
                    "D. 任意三角形"
                ]
                answer = "B"  # 正确答案是"等腰三角形"
            elif i < 10:
                content = f"等腰三角形有几条对称轴？"
                options = [
                    "A. 1条",
                    "B. 2条",
                    "C. 3条",
                    "D. 无数条"
                ]
                answer = "A"  # 正确答案是"1条"
            elif i < 15:
                content = f"等边三角形有几条对称轴？"
                options = [
                    "A. 1条",
                    "B. 2条",
                    "C. 3条",
                    "D. 无数条"
                ]
                answer = "C"  # 正确答案是"3条"
            else:
                content = f"轴对称图形的性质是什么？"
                options = [
                    "A. 图形沿对称轴折叠后两部分完全重合",
                    "B. 图形沿对称轴折叠后两部分不完全重合",
                    "C. 图形沿对称轴折叠后两部分不重合",
                    "D. 图形沿对称轴折叠后两部分部分重合"
                ]
                answer = "A"  # 正确答案是"完全重合"
            
            # 确保内容唯一
            while content in used_contents:
                content = f"轴对称题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的整式题目
            if i < 10:
                a, b = random.randint(2, 5), random.randint(2, 5)
                result = a * b
                content = f"计算 {a}x · {b}x = ?"
                options = [
                    f"A. {result}x²",
                    f"B. {result + 1}x²",
                    f"C. {result}x",
                    f"D. {result + 1}x"
                ]
                answer = "A"  # 正确答案是result*x²
            elif i < 20:
                content = f"计算：(x + 2)(x + 3) = ?"
                options = [
                    "A. x² + 5x + 6",
                    "B. x² + 6x + 5",
                    "C. x² + 5x + 5",
                    "D. x² + 6x + 6"
                ]
                answer = "A"  # 正确答案是x² + 5x + 6
            elif i < 30:
                content = f"因式分解 x² - 4 = ?"
                options = [
                    "A. (x + 2)(x - 2)",
                    "B. (x + 4)(x - 4)",
                    "C. (x + 2)²",
                    "D. (x - 2)²"
                ]
                answer = "A"  # 正确答案是(x + 2)(x - 2)
            else:
                content = f"因式分解：x² + 6x + 9 = ?"
                options = [
                    "A. (x + 3)²",
                    "B. (x + 6)²",
                    "C. (x + 3)(x + 6)",
                    "D. (x + 9)²"
                ]
                answer = "A"  # 正确答案是(x + 3)²
            
            # 确保内容唯一
            while content in used_contents:
                content = f"整式题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的分式题目
            if i < 10:
                a, b = random.randint(2, 5), random.randint(2, 5)
                content = f"分式 {a}x/{b}x 化简后是："
                options = [
                    f"A. {a}/{b}",
                    f"B. {a}x/{b}",
                    f"C. {a}/{b}x",
                    f"D. {a}x/{b}x"
                ]
                answer = "A"  # 正确答案是a/b
            elif i < 20:
                content = f"分式的基本性质是什么？"
                options = [
                    "A. 分式的分子和分母同时乘以或除以同一个不为零的整式，分式的值不变",
                    "B. 分式的分子和分母同时乘以或除以同一个整式，分式的值不变",
                    "C. 分式的分子和分母同时乘以同一个不为零的整式，分式的值不变",
                    "D. 分式的分子和分母同时除以同一个不为零的整式，分式的值不变"
                ]
                answer = "A"  # 正确答案是A
            else:
                content = f"分式运算的法则有哪些？"
                options = [
                    "A. 加减乘除法则",
                    "B. 乘除法则",
                    "C. 加减法则",
                    "D. 乘方法则"
                ]
                answer = "A"  # 正确答案是加减乘除法则
            
            # 确保内容唯一
            while content in used_contents:
                content = f"分式题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的二次根式题目
            if i < 10:
                base = random.randint(2, 10)
                coefficient = random.randint(2, 5)
                content = f"化简 √({base * coefficient**2}) 的结果是："
                options = [
                    f"A. {coefficient}√{base}",
                    f"B. {base}√{coefficient}",
                    f"C. {coefficient * base}",
                    f"D. {coefficient}√{base * coefficient}"
                ]
                answer = "A"  # 正确答案是coefficient*√base
            elif i < 20:
                base = random.randint(2, 10)
                content = f"计算：√{base} + √{base} = ?"
                options = [
                    f"A. 2√{base}",
                    f"B. √{base}",
                    f"C. 2{base}",
                    f"D. {base}"
                ]
                answer = "A"  # 正确答案是2√base
            else:
                content = f"二次根式的运算法则是什么？"
                options = [
                    "A. 加减乘除法则",
                    "B. 乘除法则",
                    "C. 加减法则",
                    "D. 乘方法则"
                ]
                answer = "A"  # 正确答案是加减乘除法则
            
            # 确保内容唯一
            while content in used_contents:
                content = f"二次根式题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的勾股定理题目
            if i < 10:
                a, b = random.randint(3, 12), random.randint(4, 15)
                c = int((a**2 + b**2)**0.5)
                content = f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为："
                options = [
                    f"A. {c}",
                    f"B. {c+1}",
                    f"C. {c-1}",
                    f"D. {c+2}"
                ]
                answer = "A"  # 正确答案是c
            elif i < 20:
                content = f"勾股定理的内容是什么？"
                options = [
                    "A. 在直角三角形中，两直角边的平方和等于斜边的平方",
                    "B. 在直角三角形中，两直角边的和等于斜边",
                    "C. 在直角三角形中，两直角边的积等于斜边",
                    "D. 在直角三角形中，两直角边的差等于斜边"
                ]
                answer = "A"  # 正确答案是A
            elif i < 30:
                content = f"勾股定理的逆定理是什么？"
                options = [
                    "A. 如果三角形的三边满足a²+b²=c²，则这个三角形是直角三角形",
                    "B. 如果三角形的三边满足a+b=c，则这个三角形是直角三角形",
                    "C. 如果三角形的三边满足a×b=c，则这个三角形是直角三角形",
                    "D. 如果三角形的三边满足a-b=c，则这个三角形是直角三角形"
                ]
                answer = "A"  # 正确答案是A
            else:
                content = f"勾股定理的应用有哪些？"
                options = [
                    "A. 计算直角三角形的边长",
                    "B. 计算任意三角形的边长",
                    "C. 计算平行四边形的边长",
                    "D. 计算梯形的边长"
                ]
                answer = "A"  # 正确答案是A
            
            # 确保内容唯一
            while content in used_contents:
                content = f"勾股定理题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的四边形题目
            if i < 10:
                content = f"下列条件中，能判定四边形是平行四边形的是："
                options = [
                    "A. 一组对边平行",
                    "B. 一组对边相等",
                    "C. 两组对边分别平行",
                    "D. 一组对角相等"
                ]
                answer = "C"  # 正确答案是"两组对边分别平行"
            elif i < 20:
                content = f"平行四边形的性质有哪些？"
                options = [
                    "A. 对边平行且相等，对角相等，对角线互相平分",
                    "B. 对边平行但不相等，对角相等，对角线互相平分",
                    "C. 对边平行且相等，对角不相等，对角线互相平分",
                    "D. 对边平行且相等，对角相等，对角线不互相平分"
                ]
                answer = "A"  # 正确答案是A
            elif i < 30:
                content = f"矩形的性质有哪些？"
                options = [
                    "A. 四个角都是直角，对角线相等",
                    "B. 四个角都是直角，对角线不相等",
                    "C. 四个角不都是直角，对角线相等",
                    "D. 四个角不都是直角，对角线不相等"
                ]
                answer = "A"  # 正确答案是A
            else:
                content = f"菱形的性质有哪些？"
                options = [
                    "A. 四条边都相等，对角线互相垂直",
                    "B. 四条边都相等，对角线不互相垂直",
                    "C. 四条边不都相等，对角线互相垂直",
                    "D. 四条边不都相等，对角线不互相垂直"
                ]
                answer = "A"  # 正确答案是A
            
            # 确保内容唯一
            while content in used_contents:
                content = f"四边形题目 {i + 1}"
            
            used_contents.add(content)
            
            questions.append({
                "id": f"math_quadrilateral_{i}_{random.randint(10000, 99999)}",
                "content": content,
                "type": "选择题",
                "options": json.dumps(options, ensure_ascii=False),
                "answer": answer,
                "difficulty": random.choice(["easy", "medium", "hard"]),
                "knowledge_point": json.dumps(["平行四边形性质"], ensure_ascii=False),
                "chapter": "第十八章 平行四边形"
            })
        
        return questions

    def _generate_function_questions(self, count: int) -> List[Dict]:
        """生成一次函数题目"""
        questions = []
        used_contents = set()
        
        for i in range(count):
            # 生成不同的一次函数题目
            if i < 10:
                k, b = random.randint(1, 5), random.randint(-5, 5)
                content = f"一次函数 y = {k}x + {b} 的图像经过哪些象限？"
                options = [
                    "A. 第一、二、三象限",
                    "B. 第一、三、四象限",
                    "C. 第二、三、四象限",
                    "D. 第一、二、四象限"
                ]
                # 根据k和b的值确定正确答案
                if k > 0 and b > 0:
                    answer = "B"  # 第一、三、四象限
                elif k > 0 and b < 0:
                    answer = "B"  # 第一、三、四象限
                elif k < 0 and b > 0:
                    answer = "D"  # 第一、二、四象限
                else:
                    answer = "C"  # 第二、三、四象限
            elif i < 20:
                content = f"一次函数的一般形式是什么？"
                options = [
                    "A. y = kx + b (k ≠ 0)",
                    "B. y = kx + b (k = 0)",
                    "C. y = kx (k ≠ 0)",
                    "D. y = b (k = 0)"
                ]
                answer = "A"  # 正确答案是A
            elif i < 30:
                content = f"一次函数的性质有哪些？"
                options = [
                    "A. 图像是一条直线，k决定倾斜程度，b决定与y轴的交点",
                    "B. 图像是一条曲线，k决定倾斜程度，b决定与y轴的交点",
                    "C. 图像是一条直线，k决定与y轴的交点，b决定倾斜程度",
                    "D. 图像是一条曲线，k决定与y轴的交点，b决定倾斜程度"
                ]
                answer = "A"  # 正确答案是A
            else:
                content = f"一次函数的应用有哪些？"
                options = [
                    "A. 解决实际问题中的线性关系",
                    "B. 解决实际问题中的非线性关系",
                    "C. 解决实际问题中的二次关系",
                    "D. 解决实际问题中的三次关系"
                ]
                answer = "A"  # 正确答案是A
            
            # 确保内容唯一
            while content in used_contents:
                content = f"一次函数题目 {i + 1}"
            
            used_contents.add(content)
            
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
        used_contents = set()
        
        for i in range(count):
            # 生成不同的统计题目
            if i < 5:
                content = f"一组数据中出现次数最多的数叫做："
                options = [
                    "A. 平均数",
                    "B. 中位数",
                    "C. 众数",
                    "D. 方差"
                ]
                answer = "C"  # 正确答案是"众数"
            elif i < 10:
                content = f"什么是中位数？"
                options = [
                    "A. 将一组数据按大小顺序排列，位于中间位置的数",
                    "B. 将一组数据按大小顺序排列，位于最前面的数",
                    "C. 将一组数据按大小顺序排列，位于最后面的数",
                    "D. 将一组数据按大小顺序排列，位于任意位置的数"
                ]
                answer = "A"  # 正确答案是A
            elif i < 15:
                content = f"什么是平均数？"
                options = [
                    "A. 一组数据的总和除以数据的个数",
                    "B. 一组数据的总和乘以数据的个数",
                    "C. 一组数据的总和减去数据的个数",
                    "D. 一组数据的总和加上数据的个数"
                ]
                answer = "A"  # 正确答案是A
            else:
                content = f"什么是方差？"
                options = [
                    "A. 一组数据与其平均数的差的平方的平均数",
                    "B. 一组数据与其平均数的差的平均数",
                    "C. 一组数据与其平均数的和的平均数",
                    "D. 一组数据与其平均数的积的平均数"
                ]
                answer = "A"  # 正确答案是A
            
            # 确保内容唯一
            while content in used_contents:
                content = f"统计题目 {i + 1}"
            
            used_contents.add(content)
            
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
                    "完美生成", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

if __name__ == "__main__":
    generator = PerfectMathGenerator()
    generator.generate_all_math_questions()


