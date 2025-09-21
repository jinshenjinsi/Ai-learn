#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
教材同步题库生成器
按照人教版初二数学标准教材结构生成题目
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class TextbookSyncGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        if not os.path.isabs(db_path):
            db_path = os.path.join(backend_dir, db_path)
        self.db_path = db_path
        
        # 人教版初二数学标准教材结构
        self.textbook_structure = {
            "八年级上册": {
                "第十一章 三角形": {
                    "重点": True,  # 重点章节
                    "知识点": ["三角形三边关系", "三角形内角和", "三角形外角", "多边形内角和"],
                    "题型": ["选择题", "填空题", "计算题", "证明题"],
                    "题量": 30
                },
                "第十二章 全等三角形": {
                    "重点": True,  # 重点章节
                    "知识点": ["全等三角形判定", "全等三角形性质", "角平分线", "线段垂直平分线"],
                    "题型": ["选择题", "填空题", "证明题", "作图题"],
                    "题量": 40
                },
                "第十三章 轴对称": {
                    "重点": False,  # 非重点章节
                    "知识点": ["轴对称图形", "等腰三角形", "等边三角形", "最短路径"],
                    "题型": ["选择题", "填空题", "作图题"],
                    "题量": 20
                },
                "第十四章 整式的乘法与因式分解": {
                    "重点": True,  # 重点章节
                    "知识点": ["幂的运算", "整式乘法", "乘法公式", "因式分解"],
                    "题型": ["选择题", "填空题", "计算题"],
                    "题量": 35
                },
                "第十五章 分式": {
                    "重点": True,  # 重点章节
                    "知识点": ["分式概念", "分式性质", "分式运算", "分式方程"],
                    "题型": ["选择题", "填空题", "计算题", "应用题"],
                    "题量": 30
                }
            },
            "八年级下册": {
                "第十六章 二次根式": {
                    "重点": True,  # 重点章节
                    "知识点": ["二次根式概念", "二次根式性质", "二次根式运算", "最简二次根式"],
                    "题型": ["选择题", "填空题", "计算题", "化简题"],
                    "题量": 35
                },
                "第十七章 勾股定理": {
                    "重点": True,  # 重点章节
                    "知识点": ["勾股定理", "勾股定理逆定理", "勾股定理应用", "勾股数"],
                    "题型": ["选择题", "填空题", "计算题", "证明题", "应用题"],
                    "题量": 40
                },
                "第十八章 平行四边形": {
                    "重点": True,  # 重点章节
                    "知识点": ["平行四边形性质", "平行四边形判定", "矩形", "菱形", "正方形"],
                    "题型": ["选择题", "填空题", "证明题", "计算题"],
                    "题量": 35
                },
                "第十九章 一次函数": {
                    "重点": True,  # 重点章节
                    "知识点": ["函数概念", "一次函数", "正比例函数", "函数图像", "函数应用"],
                    "题型": ["选择题", "填空题", "作图题", "应用题"],
                    "题量": 40
                },
                "第二十章 数据的分析": {
                    "重点": False,  # 非重点章节
                    "知识点": ["平均数", "中位数", "众数", "方差", "标准差"],
                    "题型": ["选择题", "填空题", "计算题"],
                    "题量": 20
                }
            }
        }

    def generate_standard_math_questions(self):
        """按照标准教材结构生成数学题目"""
        print("🔄 开始按教材标准结构生成数学题目...")
        
        all_questions = []
        
        for semester, chapters in self.textbook_structure.items():
            print(f"\n📚 {semester}:")
            for chapter, info in chapters.items():
                print(f"  📖 {chapter} {'(重点)' if info['重点'] else '(非重点)'} - 目标题量: {info['题量']}")
                
                questions = self._generate_chapter_questions(chapter, info)
                all_questions.extend(questions)
                print(f"    ✅ 生成 {len(questions)} 题")
        
        # 保存到数据库
        self._save_questions_to_db(all_questions)
        print(f"\n✅ 标准教材题库生成完成，共 {len(all_questions)} 题")

    def _generate_chapter_questions(self, chapter: str, info: Dict) -> List[Dict]:
        """生成单个章节的题目"""
        questions = []
        knowledge_points = info["知识点"]
        question_types = info["题型"]
        target_count = info["题量"]
        
        for i in range(target_count):
            knowledge_point = random.choice(knowledge_points)
            question_type = random.choice(question_types)
            
            # 根据重点程度调整难度分布
            if info["重点"]:
                difficulty_dist = {"easy": 0.3, "medium": 0.5, "hard": 0.2}
            else:
                difficulty_dist = {"easy": 0.6, "medium": 0.3, "hard": 0.1}
            
            rand = random.random()
            if rand < difficulty_dist["easy"]:
                difficulty = "easy"
            elif rand < difficulty_dist["easy"] + difficulty_dist["medium"]:
                difficulty = "medium"
            else:
                difficulty = "hard"
            
            question = self._create_question(chapter, knowledge_point, question_type, difficulty, i+1)
            questions.append(question)
        
        return questions

    def _create_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建具体题目"""
        
        # 根据知识点生成题目内容
        if "勾股定理" in knowledge_point:
            return self._create_pythagoras_question(chapter, knowledge_point, question_type, difficulty, index)
        elif "二次根式" in knowledge_point:
            return self._create_sqrt_question(chapter, knowledge_point, question_type, difficulty, index)
        elif "一次函数" in knowledge_point:
            return self._create_function_question(chapter, knowledge_point, question_type, difficulty, index)
        elif "平行四边形" in knowledge_point:
            return self._create_parallelogram_question(chapter, knowledge_point, question_type, difficulty, index)
        else:
            return self._create_generic_question(chapter, knowledge_point, question_type, difficulty, index)

    def _create_pythagoras_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建勾股定理题目"""
        if question_type == "选择题":
            a, b = random.randint(3, 12), random.randint(4, 15)
            c = int((a**2 + b**2)**0.5)
            wrong_answers = [c+1, c-1, c+2]
            random.shuffle(wrong_answers)
            
            return {
                "id": f"math_pythagoras_{chapter}_{index}",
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
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        
        elif question_type == "计算题":
            a, b = random.randint(5, 20), random.randint(6, 25)
            c = int((a**2 + b**2)**0.5)
            
            return {
                "id": f"math_pythagoras_{chapter}_{index}",
                "content": f"已知直角三角形两直角边分别为{a}cm和{b}cm，求斜边长。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"{c}cm",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        
        else:  # 证明题或应用题
            return {
                "id": f"math_pythagoras_{chapter}_{index}",
                "content": f"证明勾股定理：在直角三角形中，两直角边的平方和等于斜边的平方。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "设直角三角形两直角边为a、b，斜边为c，则a²+b²=c²",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_sqrt_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建二次根式题目"""
        if question_type == "选择题":
            base = random.randint(2, 10)
            coefficient = random.randint(2, 5)
            
            return {
                "id": f"math_sqrt_{chapter}_{index}",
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
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        
        else:  # 计算题或化简题
            a, b = random.randint(2, 8), random.randint(3, 12)
            
            return {
                "id": f"math_sqrt_{chapter}_{index}",
                "content": f"计算：√{a} + √{b} = ?",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"√{a} + √{b}",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_function_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建一次函数题目"""
        if question_type == "选择题":
            k, b = random.randint(1, 5), random.randint(-5, 5)
            
            return {
                "id": f"math_function_{chapter}_{index}",
                "content": f"一次函数 y = {k}x + {b} 的图像经过哪些象限？",
                "type": "选择题",
                "options": json.dumps([
                    f"A. 第一、二、三象限",
                    f"B. 第一、三、四象限",
                    f"C. 第二、三、四象限",
                    f"D. 第一、二、四象限"
                ], ensure_ascii=False),
                "answer": "B" if k > 0 and b > 0 else "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        
        else:  # 作图题或应用题
            return {
                "id": f"math_function_{chapter}_{index}",
                "content": f"画出一次函数 y = 2x + 1 的图像。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "图像为一条直线，经过点(0,1)和(-0.5,0)",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_parallelogram_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建平行四边形题目"""
        if question_type == "选择题":
            return {
                "id": f"math_parallelogram_{chapter}_{index}",
                "content": "下列条件中，能判定四边形是平行四边形的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 一组对边平行",
                    "B. 一组对边相等",
                    "C. 两组对边分别平行",
                    "D. 一组对角相等"
                ], ensure_ascii=False),
                "answer": "C",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        
        else:  # 证明题
            return {
                "id": f"math_parallelogram_{chapter}_{index}",
                "content": "证明：平行四边形的对角线互相平分。",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "利用全等三角形证明对角线互相平分",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_generic_question(self, chapter: str, knowledge_point: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建通用题目"""
        if question_type == "选择题":
            return self._create_choice_question(chapter, knowledge_point, difficulty, index)
        elif question_type == "填空题":
            return self._create_fill_question(chapter, knowledge_point, difficulty, index)
        elif question_type == "计算题":
            return self._create_calculation_question(chapter, knowledge_point, difficulty, index)
        else:  # 证明题或其他
            return self._create_proof_question(chapter, knowledge_point, difficulty, index)
    
    def _create_choice_question(self, chapter: str, knowledge_point: str, difficulty: str, index: int) -> Dict:
        """创建选择题"""
        questions = {
            "三角形三边关系": [
                "下列长度的三条线段能组成三角形的是：",
                "A. 3, 4, 8", "B. 5, 6, 11", "C. 4, 5, 6", "D. 2, 3, 6"
            ],
            "三角形内角和": [
                "一个三角形的三个内角分别为60°、70°、50°，这个三角形是：",
                "A. 锐角三角形", "B. 直角三角形", "C. 钝角三角形", "D. 等腰三角形"
            ],
            "三角形外角": [
                "三角形的一个外角等于与它不相邻的两个内角的：",
                "A. 和", "B. 差", "C. 积", "D. 商"
            ],
            "多边形内角和": [
                "一个六边形的内角和是：",
                "A. 720°", "B. 900°", "C. 1080°", "D. 1260°"
            ]
        }
        
        if knowledge_point in questions:
            q_data = questions[knowledge_point]
            return {
                "id": f"math_choice_{chapter}_{index}",
                "content": q_data[0],
                "type": "选择题",
                "options": json.dumps(q_data[1:], ensure_ascii=False),
                "answer": "C" if "六边形" in q_data[0] else "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return self._create_simple_choice_question(chapter, knowledge_point, difficulty, index)
    
    def _create_simple_choice_question(self, chapter: str, knowledge_point: str, difficulty: str, index: int) -> Dict:
        """创建简单选择题"""
        return {
            "id": f"math_simple_{chapter}_{index}",
            "content": f"关于{knowledge_point}，下列说法正确的是：",
            "type": "选择题",
            "options": json.dumps([
                "A. 选项A",
                "B. 选项B", 
                "C. 选项C",
                "D. 选项D"
            ], ensure_ascii=False),
            "answer": "A",
            "difficulty": difficulty,
            "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
            "chapter": chapter
        }
    
    def _create_fill_question(self, chapter: str, knowledge_point: str, difficulty: str, index: int) -> Dict:
        """创建填空题"""
        questions = {
            "三角形三边关系": "三角形的两边之和_____第三边。",
            "三角形内角和": "三角形的内角和等于_____度。",
            "三角形外角": "三角形的一个外角等于与它不相邻的两个内角的_____。",
            "多边形内角和": "n边形的内角和公式是_____。"
        }
        
        content = questions.get(knowledge_point, f"关于{knowledge_point}的填空题。")
        answers = {
            "三角形三边关系": "大于",
            "三角形内角和": "180",
            "三角形外角": "和",
            "多边形内角和": "(n-2)×180°"
        }
        
        return {
            "id": f"math_fill_{chapter}_{index}",
            "content": content,
            "type": "填空题",
            "options": json.dumps([], ensure_ascii=False),
            "answer": answers.get(knowledge_point, "答案"),
            "difficulty": difficulty,
            "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
            "chapter": chapter
        }
    
    def _create_calculation_question(self, chapter: str, knowledge_point: str, difficulty: str, index: int) -> Dict:
        """创建计算题"""
        if "三角形内角和" in knowledge_point:
            angle1, angle2 = random.randint(30, 80), random.randint(30, 80)
            angle3 = 180 - angle1 - angle2
            return {
                "id": f"math_calc_{chapter}_{index}",
                "content": f"已知三角形的两个内角分别为{angle1}°和{angle2}°，求第三个内角的度数。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"{angle3}°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        elif "多边形内角和" in knowledge_point:
            n = random.randint(5, 10)
            total = (n - 2) * 180
            return {
                "id": f"math_calc_{chapter}_{index}",
                "content": f"计算{n}边形的内角和。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": f"{total}°",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"math_calc_{chapter}_{index}",
                "content": f"计算关于{knowledge_point}的问题。",
                "type": "计算题",
                "options": json.dumps([], ensure_ascii=False),
                "answer": "计算结果",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
                "chapter": chapter
            }
    
    def _create_proof_question(self, chapter: str, knowledge_point: str, difficulty: str, index: int) -> Dict:
        """创建证明题"""
        return {
            "id": f"math_proof_{chapter}_{index}",
            "content": f"证明关于{knowledge_point}的定理。",
            "type": "证明题",
            "options": json.dumps([], ensure_ascii=False),
            "answer": f"根据{knowledge_point}的定义和性质进行证明。",
            "difficulty": difficulty,
            "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
            "chapter": chapter
        }

    def _save_questions_to_db(self, questions: List[Dict]):
        """保存题目到数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 先清空现有的数学题目
        cursor.execute("DELETE FROM questions WHERE subject='数学' AND grade_level='L4'")
        
        for q in questions:
            try:
                cursor.execute("""
                    INSERT INTO questions (
                        question_id, subject, grade, grade_level, content, 
                        question_type, options, answer, difficulty, 
                        knowledge_point, hint, source, chapter
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    q["id"], "数学", "初二", "L4", q["content"], 
                    q["type"], q["options"], q["answer"], q["difficulty"], 
                    q["knowledge_point"], "", "textbook_sync", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {q['id']} - {e}")
        
        conn.commit()
        conn.close()

    def get_chapter_coverage_report(self):
        """获取章节覆盖报告"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT chapter, COUNT(*) as count
            FROM questions 
            WHERE subject='数学' AND grade_level='L4' 
            GROUP BY chapter 
            ORDER BY chapter
        """)
        
        results = cursor.fetchall()
        conn.close()
        
        print("\n📊 数学章节覆盖报告：")
        for chapter, count in results:
            print(f"  {chapter}: {count} 题")
        
        return results

if __name__ == "__main__":
    generator = TextbookSyncGenerator()
    generator.generate_standard_math_questions()
    generator.get_chapter_coverage_report()
