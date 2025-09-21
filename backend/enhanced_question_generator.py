#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强版题目生成器 - 解决同质化问题，提供多样化高质量题目
"""

import sqlite3
import random
import json
import math
from datetime import datetime
from typing import List, Dict, Tuple, Any
import os

class EnhancedQuestionGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        
        # 题目类型定义
        self.question_types = {
            "选择题": ["single_choice", "multiple_choice"],
            "填空题": ["fill_blank", "calculation_blank"],
            "判断题": ["true_false", "reasoning_judge"],
            "解答题": ["proof", "calculation", "application"],
            "作图题": ["construction", "graphing"],
            "应用题": ["word_problem", "real_world"]
        }
        
        # 难度级别定义（更精细的分级）
        self.difficulty_levels = {
            "L1": {"name": "基础", "description": "直接应用基本概念", "complexity": 1},
            "L2": {"name": "理解", "description": "需要理解概念并简单应用", "complexity": 2},
            "L3": {"name": "应用", "description": "需要综合运用多个知识点", "complexity": 3},
            "L4": {"name": "分析", "description": "需要分析问题并选择合适方法", "complexity": 4},
            "L5": {"name": "综合", "description": "需要创新思维和复杂推理", "complexity": 5}
        }

    def generate_math_questions_enhanced(self, subject="数学", grade="初二"):
        """生成增强版数学题目"""
        print(f"开始生成增强版{subject}题目...")
        
        # 清空现有题目
        self.cursor.execute("DELETE FROM questions WHERE subject = ?", (subject,))
        
        # 初二数学知识体系（更详细）
        knowledge_system = {
            "勾股定理": {
                "基础概念": ["勾股定理", "勾股定理逆定理", "勾股数"],
                "应用场景": ["直角三角形计算", "距离计算", "几何证明", "实际测量"],
                "综合应用": ["与函数结合", "与几何图形结合", "与实际问题结合"]
            },
            "二次根式": {
                "基础概念": ["二次根式定义", "最简二次根式", "同类二次根式"],
                "运算规则": ["加减运算", "乘除运算", "化简运算"],
                "应用场景": ["代数式计算", "几何计算", "函数表达式"]
            },
            "一元二次方程": {
                "基础概念": ["一元二次方程定义", "根的判别式", "根与系数关系"],
                "解法": ["配方法", "公式法", "因式分解法", "图像法"],
                "应用场景": ["几何问题", "物理问题", "经济问题", "工程问题"]
            }
        }
        
        question_count = 0
        
        for chapter, topics in knowledge_system.items():
            print(f"生成 {chapter} 相关题目...")
            
            # 为每个知识点生成多种类型的题目
            for topic, subtopics in topics.items():
                for subtopic in subtopics:
                    # 生成不同难度和类型的题目
                    for difficulty in ["L1", "L2", "L3", "L4", "L5"]:
                        for question_type in ["选择题", "填空题", "判断题", "解答题", "应用题"]:
                            questions = self._generate_questions_by_topic(
                                chapter, subtopic, difficulty, question_type, grade
                            )
                            
                            for question in questions:
                                self._save_question(question, subject, grade, chapter)
                                question_count += 1
                                
                                if question_count % 100 == 0:
                                    print(f"已生成 {question_count} 道题目...")
        
        self.conn.commit()
        print(f"数学题目生成完成，共生成 {question_count} 道题目")

    def _generate_questions_by_topic(self, chapter, subtopic, difficulty, question_type, grade):
        """根据具体知识点生成题目"""
        questions = []
        
        if chapter == "勾股定理":
            questions.extend(self._generate_pythagorean_questions(subtopic, difficulty, question_type))
        elif chapter == "二次根式":
            questions.extend(self._generate_radical_questions(subtopic, difficulty, question_type))
        elif chapter == "一元二次方程":
            questions.extend(self._generate_quadratic_questions(subtopic, difficulty, question_type))
        
        return questions

    def _generate_pythagorean_questions(self, subtopic, difficulty, question_type):
        """生成勾股定理相关题目"""
        questions = []
        
        if question_type == "选择题":
            questions.extend(self._generate_pythagorean_choice_questions(subtopic, difficulty))
        elif question_type == "填空题":
            questions.extend(self._generate_pythagorean_fill_questions(subtopic, difficulty))
        elif question_type == "判断题":
            questions.extend(self._generate_pythagorean_judge_questions(subtopic, difficulty))
        elif question_type == "解答题":
            questions.extend(self._generate_pythagorean_proof_questions(subtopic, difficulty))
        elif question_type == "应用题":
            questions.extend(self._generate_pythagorean_application_questions(subtopic, difficulty))
        
        return questions

    def _generate_pythagorean_choice_questions(self, subtopic, difficulty):
        """生成勾股定理选择题"""
        questions = []
        
        # 根据难度生成不同复杂度的题目
        if difficulty == "L1":  # 基础
            for _ in range(3):
                a = random.randint(3, 8)
                b = random.randint(3, 8)
                c = int(math.sqrt(a*a + b*b))
                
                # 生成错误选项
                wrong_options = [
                    c + random.randint(1, 3),
                    c - random.randint(1, 2),
                    int(math.sqrt(a*a + b*b + random.randint(1, 5))),
                    a + b
                ]
                wrong_options = [opt for opt in wrong_options if opt != c and opt > 0]
                wrong_options = list(set(wrong_options))[:3]
                
                question = {
                    "question": f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为：",
                    "options": [
                        f"A. {c}",
                        f"B. {wrong_options[0] if len(wrong_options) > 0 else c+1}",
                        f"C. {wrong_options[1] if len(wrong_options) > 1 else c+2}",
                        f"D. {wrong_options[2] if len(wrong_options) > 2 else c+3}"
                    ],
                    "answer": "A",
                    "solution": f"根据勾股定理：斜边² = {a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，所以斜边 = √{a*a + b*b} = {c}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "勾股定理"],
                    "question_type": "选择题"
                }
                questions.append(question)
        
        elif difficulty == "L2":  # 理解
            for _ in range(3):
                # 给出斜边和一直角边，求另一直角边
                c = random.randint(10, 15)
                a = random.randint(3, c-1)
                b = int(math.sqrt(c*c - a*a))
                
                if b > 0 and b != a:  # 确保是有效的直角三角形
                    wrong_options = [
                        b + random.randint(1, 3),
                        b - random.randint(1, 2),
                        c - a,
                        a + b
                    ]
                    wrong_options = [opt for opt in wrong_options if opt != b and opt > 0]
                    wrong_options = list(set(wrong_options))[:3]
                    
                    question = {
                        "question": f"在直角三角形中，斜边长为{c}，一直角边长为{a}，则另一直角边长为：",
                        "options": [
                            f"A. {b}",
                            f"B. {wrong_options[0] if len(wrong_options) > 0 else b+1}",
                            f"C. {wrong_options[1] if len(wrong_options) > 1 else b+2}",
                            f"D. {wrong_options[2] if len(wrong_options) > 2 else b+3}"
                        ],
                        "answer": "A",
                        "solution": f"根据勾股定理：{a}² + x² = {c}²，所以 x² = {c*c} - {a*a} = {c*c - a*a}，因此 x = √{c*c - a*a} = {b}",
                        "difficulty": difficulty,
                        "knowledge_points": [subtopic, "勾股定理逆定理"],
                        "question_type": "选择题"
                    }
                    questions.append(question)
        
        elif difficulty == "L3":  # 应用
            for _ in range(3):
                # 实际应用场景
                scenarios = [
                    "梯子靠墙问题",
                    "旗杆高度问题", 
                    "对角线长度问题"
                ]
                scenario = random.choice(scenarios)
                
                if scenario == "梯子靠墙问题":
                    wall_height = random.randint(8, 12)
                    ladder_length = wall_height + random.randint(2, 4)
                    ground_distance = int(math.sqrt(ladder_length*ladder_length - wall_height*wall_height))
                    
                    question = {
                        "question": f"一架长{ladder_length}米的梯子靠在墙上，梯子顶端距离地面{wall_height}米，则梯子底端距离墙脚多少米？",
                        "options": [
                            f"A. {ground_distance}米",
                            f"B. {ground_distance + 1}米",
                            f"C. {ground_distance - 1}米",
                            f"D. {wall_height}米"
                        ],
                        "answer": "A",
                        "solution": f"设梯子底端距离墙脚x米，根据勾股定理：x² + {wall_height}² = {ladder_length}²，解得x = {ground_distance}米",
                        "difficulty": difficulty,
                        "knowledge_points": [subtopic, "勾股定理应用", "实际问题"],
                        "question_type": "选择题"
                    }
                    questions.append(question)
        
        return questions

    def _generate_pythagorean_fill_questions(self, subtopic, difficulty):
        """生成勾股定理填空题"""
        questions = []
        
        if difficulty == "L1":
            for _ in range(3):
                a = random.randint(3, 8)
                b = random.randint(3, 8)
                c = int(math.sqrt(a*a + b*b))
                
                question = {
                    "question": f"在直角三角形中，两直角边分别为{a}和{b}，则斜边长为____。",
                    "answer": str(c),
                    "solution": f"根据勾股定理：斜边² = {a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，所以斜边 = √{a*a + b*b} = {c}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "勾股定理"],
                    "question_type": "填空题"
                }
                questions.append(question)
        
        return questions

    def _generate_pythagorean_judge_questions(self, subtopic, difficulty):
        """生成勾股定理判断题"""
        questions = []
        
        for _ in range(3):
            # 生成正确的勾股数
            a = random.randint(3, 8)
            b = random.randint(3, 8)
            c = int(math.sqrt(a*a + b*b))
            
            # 随机决定是正确还是错误
            is_correct = random.choice([True, False])
            
            if is_correct:
                question_text = f"在直角三角形中，如果两直角边分别为{a}和{b}，则斜边长为{c}。"
                answer = "正确"
                solution = f"根据勾股定理验证：{a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，{c}² = {c*c}，因为{a*a + b*b} = {c*c}，所以正确。"
            else:
                # 故意给出错误的斜边
                wrong_c = c + random.randint(1, 3)
                question_text = f"在直角三角形中，如果两直角边分别为{a}和{b}，则斜边长为{wrong_c}。"
                answer = "错误"
                solution = f"根据勾股定理验证：{a}² + {b}² = {a*a} + {b*b} = {a*a + b*b}，{wrong_c}² = {wrong_c*wrong_c}，因为{a*a + b*b} ≠ {wrong_c*wrong_c}，所以错误。"
            
            question = {
                "question": question_text,
                "answer": answer,
                "solution": solution,
                "difficulty": difficulty,
                "knowledge_points": [subtopic, "勾股定理"],
                "question_type": "判断题"
            }
            questions.append(question)
        
        return questions

    def _generate_pythagorean_proof_questions(self, subtopic, difficulty):
        """生成勾股定理证明题"""
        questions = []
        
        if difficulty in ["L3", "L4", "L5"]:
            for _ in range(2):
                question = {
                    "question": "证明：在直角三角形中，两直角边的平方和等于斜边的平方。",
                    "answer": "证明过程见解答",
                    "solution": "证明方法有多种：\n1. 几何证明法：利用四个全等的直角三角形拼成正方形\n2. 代数证明法：设直角三角形三边为a、b、c，通过面积关系证明\n3. 相似三角形证明法：利用相似三角形的性质证明",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "勾股定理证明", "几何证明"],
                    "question_type": "解答题"
                }
                questions.append(question)
        
        return questions

    def _generate_pythagorean_application_questions(self, subtopic, difficulty):
        """生成勾股定理应用题"""
        questions = []
        
        if difficulty in ["L3", "L4", "L5"]:
            applications = [
                {
                    "scenario": "建筑测量",
                    "question": "建筑工人要测量一栋楼的高度，他在距离楼底20米的地方，用测角仪测得楼顶的仰角为30°。如果测角仪高度为1.5米，求这栋楼的高度。",
                    "solution": "设楼高为h米，根据题意和勾股定理，可以建立方程求解。"
                },
                {
                    "scenario": "航海问题",
                    "question": "一艘船从A港出发，向正东方向航行30海里，然后向正北方向航行40海里到达B港。求A港到B港的直线距离。",
                    "solution": "这是一个典型的勾股定理应用问题，A港到B港的直线距离就是直角三角形的斜边。"
                }
            ]
            
            for app in applications:
                question = {
                    "question": app["question"],
                    "answer": "需要计算求解",
                    "solution": app["solution"],
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "勾股定理应用", "实际问题", app["scenario"]],
                    "question_type": "应用题"
                }
                questions.append(question)
        
        return questions

    def _generate_radical_questions(self, subtopic, difficulty, question_type):
        """生成二次根式相关题目"""
        questions = []
        
        if question_type == "选择题":
            questions.extend(self._generate_radical_choice_questions(subtopic, difficulty))
        elif question_type == "填空题":
            questions.extend(self._generate_radical_fill_questions(subtopic, difficulty))
        
        return questions

    def _generate_radical_choice_questions(self, subtopic, difficulty):
        """生成二次根式选择题"""
        questions = []
        
        if difficulty == "L1":
            for _ in range(3):
                # 简单的二次根式化简
                num = random.randint(2, 10)
                perfect_square = num * num
                factor = random.randint(2, 5)
                expression = f"√{perfect_square * factor}"
                simplified = f"{num}√{factor}"
                
                wrong_options = [
                    f"{num}√{factor + 1}",
                    f"{num + 1}√{factor}",
                    f"√{perfect_square * factor}",
                    f"{num * factor}"
                ]
                
                question = {
                    "question": f"化简二次根式 {expression}：",
                    "options": [
                        f"A. {simplified}",
                        f"B. {wrong_options[0]}",
                        f"C. {wrong_options[1]}",
                        f"D. {wrong_options[2]}"
                    ],
                    "answer": "A",
                    "solution": f"因为 {perfect_square * factor} = {perfect_square} × {factor} = {num}² × {factor}，所以 √{perfect_square * factor} = {simplified}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "二次根式化简"],
                    "question_type": "选择题"
                }
                questions.append(question)
        
        return questions

    def _generate_radical_fill_questions(self, subtopic, difficulty):
        """生成二次根式填空题"""
        questions = []
        
        if difficulty == "L1":
            for _ in range(3):
                # 二次根式运算
                a = random.randint(2, 5)
                b = random.randint(2, 5)
                c = random.randint(2, 5)
                
                question = {
                    "question": f"计算：{a}√{b} + {c}√{b} = ____",
                    "answer": f"{a + c}√{b}",
                    "solution": f"同类二次根式相加，系数相加：{a}√{b} + {c}√{b} = ({a} + {c})√{b} = {a + c}√{b}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "二次根式运算"],
                    "question_type": "填空题"
                }
                questions.append(question)
        
        return questions

    def _generate_quadratic_questions(self, subtopic, difficulty, question_type):
        """生成一元二次方程相关题目"""
        questions = []
        
        if question_type == "选择题":
            questions.extend(self._generate_quadratic_choice_questions(subtopic, difficulty))
        elif question_type == "填空题":
            questions.extend(self._generate_quadratic_fill_questions(subtopic, difficulty))
        
        return questions

    def _generate_quadratic_choice_questions(self, subtopic, difficulty):
        """生成一元二次方程选择题"""
        questions = []
        
        if difficulty == "L1":
            for _ in range(3):
                # 简单的因式分解
                x1 = random.randint(1, 5)
                x2 = random.randint(1, 5)
                if x1 == x2:
                    x2 += 1
                
                # 构造方程 (x - x1)(x - x2) = 0
                a = 1
                b = -(x1 + x2)
                c = x1 * x2
                
                question = {
                    "question": f"方程 x² + {b}x + {c} = 0 的解是：",
                    "options": [
                        f"A. x₁ = {x1}, x₂ = {x2}",
                        f"B. x₁ = {-x1}, x₂ = {-x2}",
                        f"C. x₁ = {x1}, x₂ = {-x2}",
                        f"D. x₁ = {-x1}, x₂ = {x2}"
                    ],
                    "answer": "A",
                    "solution": f"将方程因式分解：(x - {x1})(x - {x2}) = 0，所以 x₁ = {x1}, x₂ = {x2}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "一元二次方程解法", "因式分解法"],
                    "question_type": "选择题"
                }
                questions.append(question)
        
        return questions

    def _generate_quadratic_fill_questions(self, subtopic, difficulty):
        """生成一元二次方程填空题"""
        questions = []
        
        if difficulty == "L1":
            for _ in range(3):
                # 判别式问题
                a = random.randint(1, 3)
                b = random.randint(1, 5)
                c = random.randint(1, 5)
                
                discriminant = b * b - 4 * a * c
                
                if discriminant > 0:
                    root_type = "两个不相等的实数根"
                elif discriminant == 0:
                    root_type = "两个相等的实数根"
                else:
                    root_type = "无实数根"
                
                question = {
                    "question": f"方程 {a}x² + {b}x + {c} = 0 的判别式 Δ = ____，方程有____。",
                    "answer": f"{discriminant}, {root_type}",
                    "solution": f"判别式 Δ = b² - 4ac = {b}² - 4×{a}×{c} = {b*b} - {4*a*c} = {discriminant}，因为Δ {discriminant}，所以方程有{root_type}",
                    "difficulty": difficulty,
                    "knowledge_points": [subtopic, "判别式", "根的情况"],
                    "question_type": "填空题"
                }
                questions.append(question)
        
        return questions

    def _save_question(self, question, subject, grade, chapter):
        """保存题目到数据库"""
        try:
            self.cursor.execute("""
                INSERT INTO questions (
                    question_id, subject, grade, grade_level, chapter, knowledge_point, 
                    question_type, content, options, answer, difficulty, score, 
                    estimated_time, hint, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                f"{subject}_{chapter}_{random.randint(10000, 99999)}_{int(datetime.now().timestamp())}",
                subject,
                grade,
                question["difficulty"],
                chapter,
                ", ".join(question["knowledge_points"]),
                question["question_type"],
                question["question"],
                json.dumps(question.get("options", []), ensure_ascii=False),
                question["answer"],
                question["difficulty"],
                1,  # score
                5,  # estimated_time
                question.get("solution", ""),
                datetime.now().isoformat(),
                datetime.now().isoformat()
            ))
        except Exception as e:
            print(f"保存题目失败: {e}")

    def generate_all_subjects_enhanced(self):
        """生成所有学科的增强版题目"""
        subjects = ["数学", "物理", "化学", "生物", "语文", "英语"]
        
        for subject in subjects:
            print(f"\n开始生成 {subject} 增强版题目...")
            if subject == "数学":
                self.generate_math_questions_enhanced(subject, "初二")
            # 可以在这里添加其他学科的处理逻辑
        
        self.conn.close()
        print("\n所有学科题目生成完成！")

if __name__ == "__main__":
    generator = EnhancedQuestionGenerator()
    generator.generate_all_subjects_enhanced()
