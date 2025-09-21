#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多样化数学题目生成器
确保每个题目都有独特的内容
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class DiverseMathGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path
        
        # 预定义的题目模板，确保多样性
        self.question_templates = {
            "第十一章 三角形": {
                "三角形三边关系": [
                    "下列长度的三条线段能组成三角形的是：",
                    "三角形的两边之和_____第三边。",
                    "已知三角形的两边长分别为{a}和{b}，第三边的长度范围是：",
                    "判断：长度为{a}、{b}、{c}的三条线段能否组成三角形？",
                    "三角形三边关系定理的内容是什么？"
                ],
                "三角形内角和": [
                    "三角形的内角和等于_____度。",
                    "已知三角形的两个内角分别为{a}°和{b}°，求第三个内角的度数。",
                    "一个三角形的三个内角分别为{a}°、{b}°、{c}°，这个三角形是：",
                    "计算：三角形内角和公式是什么？",
                    "证明：三角形内角和等于180°。"
                ],
                "三角形外角": [
                    "三角形的一个外角等于与它不相邻的两个内角的：",
                    "三角形的一个外角等于与它不相邻的两个内角的_____。",
                    "已知三角形的一个内角为{a}°，求其相邻外角的度数。",
                    "三角形外角定理的内容是什么？",
                    "计算：三角形外角与内角的关系。"
                ],
                "多边形内角和": [
                    "n边形的内角和公式是_____。",
                    "一个{n}边形的内角和是：",
                    "计算{n}边形的内角和。",
                    "已知多边形内角和为{total}°，求这个多边形的边数。",
                    "多边形内角和公式的推导过程。"
                ],
                "等腰三角形": [
                    "等腰三角形的两个底角：",
                    "等腰三角形的性质有哪些？",
                    "已知等腰三角形的顶角为{a}°，求底角的度数。",
                    "等腰三角形的判定方法有哪些？",
                    "等腰三角形的高、中线、角平分线有什么特点？"
                ],
                "等边三角形": [
                    "等边三角形的每个内角都是：",
                    "等边三角形的性质有哪些？",
                    "等边三角形与等腰三角形的关系是什么？",
                    "等边三角形的判定条件有哪些？",
                    "等边三角形的对称轴有几条？"
                ]
            },
            "第十二章 全等三角形": {
                "全等三角形判定": [
                    "下列条件中，能判定两个三角形全等的是：",
                    "全等三角形的判定方法有哪些？",
                    "SSS判定定理的内容是什么？",
                    "SAS判定定理的条件是什么？",
                    "ASA判定定理适用于什么情况？"
                ],
                "全等三角形性质": [
                    "全等三角形的对应边和对应角有什么关系？",
                    "全等三角形的性质有哪些？",
                    "全等三角形的周长和面积有什么关系？",
                    "全等三角形的高、中线、角平分线有什么关系？",
                    "全等三角形的应用有哪些？"
                ]
            }
        }

    def generate_all_math_questions(self):
        """生成所有数学题目"""
        print("🔄 开始生成多样化数学题目...")
        
        all_questions = []
        for chapter, knowledge_points in self.question_templates.items():
            print(f"  📖 {chapter}")
            chapter_questions = []
            
            for knowledge_point, templates in knowledge_points.items():
                print(f"    📝 {knowledge_point} - {len(templates)} 个模板")
                
                for i, template in enumerate(templates):
                    # 为每个模板生成多个变体
                    for variant in range(3):  # 每个模板生成3个变体
                        question = self._create_question_from_template(
                            chapter, knowledge_point, template, i * 3 + variant
                        )
                        chapter_questions.append(question)
            
            all_questions.extend(chapter_questions)
            print(f"    ✅ 生成 {len(chapter_questions)} 题")
        
        self._save_questions_to_db(all_questions)
        print(f"\n✅ 数学题目生成完成，共 {len(all_questions)} 题")

    def _create_question_from_template(self, chapter: str, knowledge_point: str, template: str, index: int) -> Dict:
        """从模板创建题目"""
        # 生成随机参数
        a = random.randint(3, 10)
        b = random.randint(4, 12)
        c = random.randint(5, 15)
        n = random.randint(5, 10)
        total = (n - 2) * 180
        
        # 替换模板中的占位符
        content = template.format(a=a, b=b, c=c, n=n, total=total)
        
        # 确定题目类型
        if "：" in content and "A." not in content:
            question_type = "填空题"
            options = []
            answer = self._get_fill_answer(knowledge_point, template)
        elif "A." in content or "B." in content:
            question_type = "选择题"
            options, answer = self._get_choice_options_and_answer(knowledge_point, template, a, b, c, n, total)
        elif "计算" in content or "求" in content:
            question_type = "计算题"
            options = []
            answer = self._get_calculation_answer(knowledge_point, template, a, b, c, n, total)
        else:
            question_type = "简答题"
            options = []
            answer = self._get_explanation_answer(knowledge_point, template)
        
        return {
            "id": f"math_diverse_{chapter}_{index}_{random.randint(1000, 9999)}",
            "content": content,
            "type": question_type,
            "options": json.dumps(options, ensure_ascii=False),
            "answer": answer,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "knowledge_point": json.dumps([knowledge_point], ensure_ascii=False),
            "chapter": chapter
        }

    def _get_fill_answer(self, knowledge_point: str, template: str) -> str:
        """获取填空题答案"""
        if "三角形三边关系" in knowledge_point:
            return "大于"
        elif "三角形内角和" in knowledge_point:
            return "180"
        elif "三角形外角" in knowledge_point:
            return "和"
        elif "多边形内角和" in knowledge_point:
            return "(n-2)×180°"
        else:
            return "根据相关定理"

    def _get_choice_options_and_answer(self, knowledge_point: str, template: str, a, b, c, n, total) -> tuple:
        """获取选择题选项和答案"""
        if "三角形三边关系" in knowledge_point:
            # 确保能组成三角形
            if a + b <= c:
                c = a + b - 1
            options = [
                f"A. {a}, {b}, {c}",
                f"B. {a+1}, {b}, {c+2}",
                f"C. {a-1}, {b+1}, {c}",
                f"D. {a}, {b+2}, {c-1}"
            ]
            return options, "A"
        
        elif "三角形内角和" in knowledge_point:
            angle3 = 180 - a - b
            options = [
                "A. 锐角三角形",
                "B. 直角三角形",
                "C. 钝角三角形",
                "D. 等腰三角形"
            ]
            if max(a, b, angle3) < 90:
                return options, "A"
            elif max(a, b, angle3) == 90:
                return options, "B"
            else:
                return options, "C"
        
        elif "三角形外角" in knowledge_point:
            options = [
                "A. 和",
                "B. 差",
                "C. 积",
                "D. 商"
            ]
            return options, "A"
        
        elif "多边形内角和" in knowledge_point:
            options = [
                f"A. {total}°",
                f"B. {total + 180}°",
                f"C. {total - 180}°",
                f"D. {total + 360}°"
            ]
            return options, "A"
        
        elif "等腰三角形" in knowledge_point:
            options = [
                "A. 相等",
                "B. 不相等",
                "C. 互补",
                "D. 互余"
            ]
            return options, "A"
        
        elif "等边三角形" in knowledge_point:
            options = [
                "A. 60°",
                "B. 90°",
                "C. 120°",
                "D. 180°"
            ]
            return options, "A"
        
        else:
            options = ["A. 选项A", "B. 选项B", "C. 选项C", "D. 选项D"]
            return options, "A"

    def _get_calculation_answer(self, knowledge_point: str, template: str, a, b, c, n, total) -> str:
        """获取计算题答案"""
        if "三角形内角和" in knowledge_point:
            angle3 = 180 - a - b
            return f"{angle3}°"
        elif "多边形内角和" in knowledge_point:
            return f"{total}°"
        elif "三角形外角" in knowledge_point:
            return f"{180 - a}°"
        else:
            return "计算结果"

    def _get_explanation_answer(self, knowledge_point: str, template: str) -> str:
        """获取简答题答案"""
        if "三角形三边关系" in knowledge_point:
            return "三角形任意两边之和大于第三边"
        elif "三角形内角和" in knowledge_point:
            return "三角形内角和等于180°"
        elif "三角形外角" in knowledge_point:
            return "三角形的一个外角等于与它不相邻的两个内角的和"
        elif "多边形内角和" in knowledge_point:
            return "n边形的内角和公式是(n-2)×180°"
        elif "等腰三角形" in knowledge_point:
            return "两底角相等，两腰相等"
        elif "等边三角形" in knowledge_point:
            return "三边相等，三个内角都是60°"
        else:
            return "根据相关定理和性质"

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
                    "多样化生成", q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

if __name__ == "__main__":
    generator = DiverseMathGenerator()
    generator.generate_all_math_questions()


