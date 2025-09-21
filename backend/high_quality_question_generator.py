#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高质量题目生成器 - 解决同质化问题，提供最优练习题
"""

import sqlite3
import random
import json
from datetime import datetime

# 数据库路径
DB_PATH = '/Users/jinshenjinsi/Desktop/jinqi/AI学习/enhanced_ai_study.db'

class HighQualityQuestionGenerator:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        
    def clear_subject_questions(self, subject):
        """清空指定学科的所有题目"""
        self.cursor.execute("DELETE FROM questions WHERE subject = ?", (subject,))
        self.conn.commit()
        print(f"已清空 {subject} 学科的所有题目")
    
    def generate_chemistry_questions(self):
        """生成高质量化学题目"""
        print("开始生成高质量化学题目...")
        
        # 化学方程式配平题目
        equations = [
            {
                "equation": "2H2 + O2 → 2H2O",
                "question": "氢气与氧气反应生成水的化学方程式配平正确的是：",
                "options": [
                    "A. 2H2 + O2 → 2H2O",
                    "B. H2 + O2 → H2O", 
                    "C. 4H2 + 2O2 → 4H2O",
                    "D. H2 + 2O2 → H2O2"
                ],
                "answer": "A",
                "knowledge_point": "化学方程式配平"
            },
            {
                "equation": "CaCO3 + 2HCl → CaCl2 + H2O + CO2",
                "question": "碳酸钙与盐酸反应的化学方程式是：",
                "options": [
                    "A. CaCO3 + 2HCl → CaCl2 + H2O + CO2",
                    "B. CaCO3 + HCl → CaCl2 + H2O + CO2",
                    "C. CaCO3 + 2HCl → CaCl + H2O + CO2",
                    "D. CaCO3 + HCl → CaCl2 + H2O + CO"
                ],
                "answer": "A",
                "knowledge_point": "酸与盐反应"
            },
            {
                "equation": "2NaOH + H2SO4 → Na2SO4 + 2H2O",
                "question": "氢氧化钠与硫酸反应的化学方程式配平正确的是：",
                "options": [
                    "A. 2NaOH + H2SO4 → Na2SO4 + 2H2O",
                    "B. NaOH + H2SO4 → Na2SO4 + H2O",
                    "C. 4NaOH + 2H2SO4 → 2Na2SO4 + 4H2O",
                    "D. NaOH + H2SO4 → NaSO4 + H2O"
                ],
                "answer": "A",
                "knowledge_point": "碱与酸反应"
            }
        ]
        
        # 化学性质题目
        properties = [
            {
                "question": "下列物质中，属于酸的是：",
                "options": [
                    "A. NaOH",
                    "B. HCl", 
                    "C. NaCl",
                    "D. CaCO3"
                ],
                "answer": "B",
                "knowledge_point": "酸的分类"
            },
            {
                "question": "下列物质中，属于碱的是：",
                "options": [
                    "A. H2SO4",
                    "B. Ca(OH)2",
                    "C. CO2",
                    "D. NaCl"
                ],
                "answer": "B",
                "knowledge_point": "碱的分类"
            },
            {
                "question": "下列物质中，属于盐的是：",
                "options": [
                    "A. HCl",
                    "B. NaOH",
                    "C. Na2CO3",
                    "D. H2O"
                ],
                "answer": "C",
                "knowledge_point": "盐的分类"
            }
        ]
        
        # 化学计算题目
        calculations = [
            {
                "question": "2mol H2与1mol O2完全反应，生成水的质量是（H=1, O=16）：",
                "options": [
                    "A. 18g",
                    "B. 36g",
                    "C. 54g", 
                    "D. 72g"
                ],
                "answer": "B",
                "knowledge_point": "化学计算"
            },
            {
                "question": "1mol CaCO3与足量盐酸反应，生成CO2的体积（标准状况下）是：",
                "options": [
                    "A. 11.2L",
                    "B. 22.4L",
                    "C. 33.6L",
                    "D. 44.8L"
                ],
                "answer": "B",
                "knowledge_point": "气体摩尔体积"
            }
        ]
        
        all_questions = equations + properties + calculations
        
        # 插入题目
        for i, q in enumerate(all_questions):
            question_id = f"chem_hq_{i+1:03d}"
            self.cursor.execute("""
                INSERT INTO questions (question_id, subject, grade, grade_level, chapter, content, question_type, options, answer, difficulty, knowledge_point, hint, source_paper)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question_id,
                "化学",
                "初二",
                "L4",
                "第一章 化学方程式",
                q["question"],
                "选择题",
                json.dumps(q["options"], ensure_ascii=False),
                q["answer"],
                "中等",
                q["knowledge_point"],
                "仔细分析化学方程式的配平规则",
                "高质量题库"
            ))
        
        self.conn.commit()
        print(f"已生成 {len(all_questions)} 道高质量化学题目")
    
    def generate_english_questions(self):
        """生成高质量英语题目"""
        print("开始生成高质量英语题目...")
        
        # 语法题目
        grammar_questions = [
            {
                "question": "I _____ to the library yesterday.",
                "options": [
                    "A. go",
                    "B. went",
                    "C. goes", 
                    "D. going"
                ],
                "answer": "B",
                "knowledge_point": "过去时态"
            },
            {
                "question": "She _____ English every day.",
                "options": [
                    "A. study",
                    "B. studies",
                    "C. studied",
                    "D. studying"
                ],
                "answer": "B",
                "knowledge_point": "一般现在时"
            },
            {
                "question": "They _____ playing football now.",
                "options": [
                    "A. is",
                    "B. are",
                    "C. was",
                    "D. were"
                ],
                "answer": "B",
                "knowledge_point": "现在进行时"
            }
        ]
        
        # 词汇题目
        vocabulary_questions = [
            {
                "question": "What does 'vacation' mean?",
                "options": [
                    "A. 工作",
                    "B. 假期",
                    "C. 学习",
                    "D. 运动"
                ],
                "answer": "B",
                "knowledge_point": "词汇理解"
            },
            {
                "question": "Choose the correct spelling:",
                "options": [
                    "A. beautiful",
                    "B. beautifull",
                    "C. beautifel",
                    "D. beautifal"
                ],
                "answer": "A",
                "knowledge_point": "拼写"
            }
        ]
        
        # 阅读理解题目
        reading_questions = [
            {
                "question": "According to the text, where did Tom go on vacation?",
                "options": [
                    "A. Beijing",
                    "B. Shanghai",
                    "C. Guangzhou",
                    "D. Shenzhen"
                ],
                "answer": "A",
                "knowledge_point": "阅读理解"
            }
        ]
        
        all_questions = grammar_questions + vocabulary_questions + reading_questions
        
        # 插入题目
        for i, q in enumerate(all_questions):
            question_id = f"eng_hq_{i+1:03d}"
            self.cursor.execute("""
                INSERT INTO questions (question_id, subject, grade, grade_level, chapter, content, question_type, options, answer, difficulty, knowledge_point, hint, source_paper)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question_id,
                "英语",
                "初二",
                "L4",
                "Unit 1 Where did you go on vacation?",
                q["question"],
                "选择题",
                json.dumps(q["options"], ensure_ascii=False),
                q["answer"],
                "中等",
                q["knowledge_point"],
                "仔细分析语法规则和词汇含义",
                "高质量题库"
            ))
        
        self.conn.commit()
        print(f"已生成 {len(all_questions)} 道高质量英语题目")
    
    def generate_chinese_questions(self):
        """生成高质量语文题目"""
        print("开始生成高质量语文题目...")
        
        # 字音字形题目
        pronunciation_questions = [
            {
                "question": "下列词语中读音正确的是：",
                "options": [
                    "A. 机械(xiè)",
                    "B. 机械(jiè)",
                    "C. 机械(xié)",
                    "D. 机械(jié)"
                ],
                "answer": "A",
                "knowledge_point": "字音"
            },
            {
                "question": "下列词语中字形正确的是：",
                "options": [
                    "A. 机械",
                    "B. 机诫",
                    "C. 机戒",
                    "D. 机械"
                ],
                "answer": "A",
                "knowledge_point": "字形"
            }
        ]
        
        # 词语理解题目
        vocabulary_questions = [
            {
                "question": "下列词语中'机械'的含义是：",
                "options": [
                    "A. 机器设备",
                    "B. 死板不灵活",
                    "C. 机械运动",
                    "D. 以上都是"
                ],
                "answer": "D",
                "knowledge_point": "词语理解"
            }
        ]
        
        # 阅读理解题目
        reading_questions = [
            {
                "question": "根据文章内容，作者的主要观点是：",
                "options": [
                    "A. 科技发展的重要性",
                    "B. 环境保护的必要性",
                    "C. 教育改革的紧迫性",
                    "D. 文化传承的意义"
                ],
                "answer": "A",
                "knowledge_point": "阅读理解"
            }
        ]
        
        all_questions = pronunciation_questions + vocabulary_questions + reading_questions
        
        # 插入题目
        for i, q in enumerate(all_questions):
            question_id = f"chi_hq_{i+1:03d}"
            self.cursor.execute("""
                INSERT INTO questions (question_id, subject, grade, grade_level, chapter, content, question_type, options, answer, difficulty, knowledge_point, hint, source_paper)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question_id,
                "语文",
                "初二",
                "L4",
                "第一单元 新闻阅读",
                q["question"],
                "选择题",
                json.dumps(q["options"], ensure_ascii=False),
                q["answer"],
                "中等",
                q["knowledge_point"],
                "仔细分析字音字形和词语含义",
                "高质量题库"
            ))
        
        self.conn.commit()
        print(f"已生成 {len(all_questions)} 道高质量语文题目")
    
    def generate_biology_questions(self):
        """生成高质量生物题目"""
        print("开始生成高质量生物题目...")
        
        # 细胞结构题目
        cell_questions = [
            {
                "question": "细胞膜的主要功能是：",
                "options": [
                    "A. 控制物质进出细胞",
                    "B. 提供细胞能量",
                    "C. 合成蛋白质",
                    "D. 储存遗传信息"
                ],
                "answer": "A",
                "knowledge_point": "细胞结构"
            },
            {
                "question": "细胞核的主要功能是：",
                "options": [
                    "A. 控制细胞活动",
                    "B. 提供细胞能量",
                    "C. 合成蛋白质",
                    "D. 储存营养物质"
                ],
                "answer": "A",
                "knowledge_point": "细胞结构"
            }
        ]
        
        # 生物分类题目
        classification_questions = [
            {
                "question": "下列动物中属于哺乳动物的是：",
                "options": [
                    "A. 鸟类",
                    "B. 鱼类",
                    "C. 人类",
                    "D. 爬行动物"
                ],
                "answer": "C",
                "knowledge_point": "动物分类"
            },
            {
                "question": "下列植物中属于被子植物的是：",
                "options": [
                    "A. 松树",
                    "B. 蕨类",
                    "C. 苹果树",
                    "D. 苔藓"
                ],
                "answer": "C",
                "knowledge_point": "植物分类"
            }
        ]
        
        # 生态系统题目
        ecosystem_questions = [
            {
                "question": "生态系统中，生产者主要是指：",
                "options": [
                    "A. 动物",
                    "B. 植物",
                    "C. 细菌",
                    "D. 真菌"
                ],
                "answer": "B",
                "knowledge_point": "生态系统"
            }
        ]
        
        all_questions = cell_questions + classification_questions + ecosystem_questions
        
        # 插入题目
        for i, q in enumerate(all_questions):
            question_id = f"bio_hq_{i+1:03d}"
            self.cursor.execute("""
                INSERT INTO questions (question_id, subject, grade, grade_level, chapter, content, question_type, options, answer, difficulty, knowledge_point, hint, source_paper)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                question_id,
                "生物",
                "初二",
                "L4",
                "第一章 动物的主要类群",
                q["question"],
                "选择题",
                json.dumps(q["options"], ensure_ascii=False),
                q["answer"],
                "中等",
                q["knowledge_point"],
                "仔细分析生物结构和功能",
                "高质量题库"
            ))
        
        self.conn.commit()
        print(f"已生成 {len(all_questions)} 道高质量生物题目")
    
    def generate_all_subjects(self):
        """生成所有学科的高质量题目"""
        subjects = ["化学", "英语", "语文", "生物"]
        
        for subject in subjects:
            print(f"\n=== 开始处理 {subject} 学科 ===")
            self.clear_subject_questions(subject)
            
            if subject == "化学":
                self.generate_chemistry_questions()
            elif subject == "英语":
                self.generate_english_questions()
            elif subject == "语文":
                self.generate_chinese_questions()
            elif subject == "生物":
                self.generate_biology_questions()
        
        print("\n=== 所有学科高质量题目生成完成 ===")
    
    def verify_questions(self):
        """验证题目质量"""
        print("\n=== 验证题目质量 ===")
        
        subjects = ["化学", "英语", "语文", "生物"]
        
        for subject in subjects:
            self.cursor.execute("""
                SELECT COUNT(*) FROM questions WHERE subject = ?
            """, (subject,))
            count = self.cursor.fetchone()[0]
            
            self.cursor.execute("""
                SELECT content FROM questions WHERE subject = ? LIMIT 5
            """, (subject,))
            samples = [row[0] for row in self.cursor.fetchall()]
            
            print(f"{subject}: {count} 道题目")
            for i, sample in enumerate(samples, 1):
                print(f"  {i}. {sample}")
            print()
    
    def close(self):
        """关闭数据库连接"""
        self.conn.close()

if __name__ == "__main__":
    generator = HighQualityQuestionGenerator()
    
    try:
        generator.generate_all_subjects()
        generator.verify_questions()
    finally:
        generator.close()
