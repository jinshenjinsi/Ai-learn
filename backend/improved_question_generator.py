#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
改进的题目生成器 - 基于ChatGPT建议
解决题目重复、内容单一的问题
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class ImprovedQuestionGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        # 统一数据库路径
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path

    def generate_diverse_biology_questions(self, grade: str, count: int = 30) -> List[Dict]:
        """生成多样化的生物题目"""
        questions = []
        
        if grade == "初二":
            # 细胞结构相关 - 多种题型
            cell_questions = [
                {
                    "content": "植物细胞与动物细胞的主要区别是什么？",
                    "type": "选择题",
                    "options": [
                        "植物细胞有细胞壁，动物细胞没有",
                        "植物细胞有叶绿体，动物细胞没有", 
                        "植物细胞有液泡，动物细胞没有",
                        "以上都是"
                    ],
                    "answer": "D",
                    "knowledge_points": ["细胞结构", "植物细胞", "动物细胞"],
                    "difficulty": "easy"
                },
                {
                    "content": "下列哪项是动物细胞特有的结构？",
                    "type": "选择题", 
                    "options": [
                        "细胞壁",
                        "叶绿体",
                        "中心体",
                        "液泡"
                    ],
                    "answer": "C",
                    "knowledge_points": ["细胞结构", "动物细胞"],
                    "difficulty": "medium"
                },
                {
                    "content": "细胞膜的主要功能是什么？请简要说明。",
                    "type": "简答题",
                    "options": [],
                    "answer": "控制物质进出细胞，维持细胞内部环境的稳定",
                    "knowledge_points": ["细胞膜", "细胞功能"],
                    "difficulty": "medium"
                }
            ]
            
            # 生态系统相关
            ecosystem_questions = [
                {
                    "content": "生态系统中，生产者、消费者、分解者的关系是什么？",
                    "type": "选择题",
                    "options": [
                        "生产者制造有机物，消费者消耗有机物，分解者分解有机物",
                        "三者没有关系",
                        "只有生产者和消费者有关系",
                        "只有消费者和分解者有关系"
                    ],
                    "answer": "A",
                    "knowledge_points": ["生态系统", "营养关系"],
                    "difficulty": "easy"
                },
                {
                    "content": "食物链中，能量流动的特点是什么？",
                    "type": "简答题",
                    "options": [],
                    "answer": "单向流动，逐级递减，传递效率约为10-20%",
                    "knowledge_points": ["食物链", "能量流动"],
                    "difficulty": "hard"
                }
            ]
            
            # 遗传相关
            genetics_questions = [
                {
                    "content": "基因是什么？它在遗传中起什么作用？",
                    "type": "简答题",
                    "options": [],
                    "answer": "基因是控制生物性状的遗传物质片段，决定生物的遗传特征",
                    "knowledge_points": ["基因", "遗传"],
                    "difficulty": "medium"
                },
                {
                    "content": "下列哪项不是遗传的基本规律？",
                    "type": "选择题",
                    "options": [
                        "分离定律",
                        "自由组合定律",
                        "连锁互换定律", 
                        "进化定律"
                    ],
                    "answer": "D",
                    "knowledge_points": ["遗传规律"],
                    "difficulty": "hard"
                }
            ]
            
            # 环境与保护
            environment_questions = [
                {
                    "content": "生物多样性包括哪些方面？",
                    "type": "选择题",
                    "options": [
                        "物种多样性、遗传多样性、生态系统多样性",
                        "只有物种多样性",
                        "只有遗传多样性",
                        "只有生态系统多样性"
                    ],
                    "answer": "A",
                    "knowledge_points": ["生物多样性", "环境保护"],
                    "difficulty": "easy"
                },
                {
                    "content": "为什么保护生物多样性很重要？",
                    "type": "简答题",
                    "options": [],
                    "answer": "维持生态平衡，提供生态服务，具有经济价值，保护人类生存环境",
                    "knowledge_points": ["生物多样性", "环境保护"],
                    "difficulty": "medium"
                }
            ]
            
            # 组合所有题目
            all_questions = (cell_questions + ecosystem_questions + 
                           genetics_questions + environment_questions)
            
            # 随机选择并添加变化
            for i in range(min(count, len(all_questions))):
                q = all_questions[i % len(all_questions)].copy()
                q["id"] = f"bio_diverse_{i+1}"
                q["grade"] = grade
                q["grade_level"] = "L4"
                q["subject"] = "生物"
                q["options"] = json.dumps(q["options"], ensure_ascii=False)
                q["knowledge_points"] = json.dumps(q["knowledge_points"], ensure_ascii=False)
                questions.append(q)
        
        return questions

    def generate_diverse_english_questions(self, grade: str, count: int = 30) -> List[Dict]:
        """生成多样化的英语题目"""
        questions = []
        
        if grade == "初二":
            # 语法相关 - 多种时态
            grammar_questions = [
                {
                    "content": "I usually _____ (go) to school by bike.",
                    "type": "填空题",
                    "options": [],
                    "answer": "go",
                    "knowledge_points": ["一般现在时", "动词原形"],
                    "difficulty": "easy"
                },
                {
                    "content": "He _____ (play) basketball yesterday.",
                    "type": "填空题", 
                    "options": [],
                    "answer": "played",
                    "knowledge_points": ["一般过去时", "动词过去式"],
                    "difficulty": "easy"
                },
                {
                    "content": "We _____ (study) English for three years.",
                    "type": "填空题",
                    "options": [],
                    "answer": "have been studying",
                    "knowledge_points": ["现在完成进行时", "时态"],
                    "difficulty": "hard"
                },
                {
                    "content": "By next year, she _____ (finish) her studies.",
                    "type": "填空题",
                    "options": [],
                    "answer": "will have finished",
                    "knowledge_points": ["将来完成时", "时态"],
                    "difficulty": "hard"
                }
            ]
            
            # 词汇相关
            vocabulary_questions = [
                {
                    "content": "What does 'environment' mean?",
                    "type": "选择题",
                    "options": [
                        "环境",
                        "教育", 
                        "经济",
                        "娱乐"
                    ],
                    "answer": "A",
                    "knowledge_points": ["词汇", "词义理解"],
                    "difficulty": "medium"
                },
                {
                    "content": "Choose the correct form: The book is very _____ (interest).",
                    "type": "选择题",
                    "options": [
                        "interest",
                        "interesting",
                        "interested",
                        "interests"
                    ],
                    "answer": "B",
                    "knowledge_points": ["形容词", "词汇变化"],
                    "difficulty": "medium"
                }
            ]
            
            # 阅读理解
            reading_questions = [
                {
                    "content": "Read the passage and answer: What is the main idea?",
                    "type": "选择题",
                    "options": [
                        "Technology is changing our lives",
                        "Education is important",
                        "Health is the most important",
                        "Money can buy happiness"
                    ],
                    "answer": "A",
                    "knowledge_points": ["阅读理解", "主旨大意"],
                    "difficulty": "medium"
                },
                {
                    "content": "According to the text, what should we do to protect the environment?",
                    "type": "简答题",
                    "options": [],
                    "answer": "We should reduce waste, recycle materials, and use renewable energy.",
                    "knowledge_points": ["阅读理解", "环保"],
                    "difficulty": "medium"
                }
            ]
            
            # 写作相关
            writing_questions = [
                {
                    "content": "Write a short paragraph about your favorite hobby.",
                    "type": "作文题",
                    "options": [],
                    "answer": "My favorite hobby is reading books. I enjoy reading different types of books because they help me learn new things and improve my knowledge. Reading also helps me relax after a busy day at school.",
                    "knowledge_points": ["写作", "个人爱好"],
                    "difficulty": "medium"
                },
                {
                    "content": "How to write a formal letter? What are the main parts?",
                    "type": "简答题",
                    "options": [],
                    "answer": "A formal letter includes: heading, date, inside address, salutation, body, closing, and signature.",
                    "knowledge_points": ["写作", "正式信件"],
                    "difficulty": "hard"
                }
            ]
            
            # 组合所有题目
            all_questions = (grammar_questions + vocabulary_questions + 
                           reading_questions + writing_questions)
            
            # 随机选择并添加变化
            for i in range(min(count, len(all_questions))):
                q = all_questions[i % len(all_questions)].copy()
                q["id"] = f"eng_diverse_{i+1}"
                q["grade"] = grade
                q["grade_level"] = "L4"
                q["subject"] = "英语"
                q["options"] = json.dumps(q["options"], ensure_ascii=False)
                q["knowledge_points"] = json.dumps(q["knowledge_points"], ensure_ascii=False)
                questions.append(q)
        
        return questions

    def generate_diverse_chinese_questions(self, grade: str, count: int = 30) -> List[Dict]:
        """生成多样化的语文题目"""
        questions = []
        
        if grade == "初二":
            # 古诗词相关
            poetry_questions = [
                {
                    "content": "《静夜思》的作者是谁？这首诗表达了什么情感？",
                    "type": "选择题",
                    "options": [
                        "李白，思乡之情",
                        "杜甫，忧国忧民",
                        "王维，山水之乐",
                        "苏轼，豪放之情"
                    ],
                    "answer": "A",
                    "knowledge_points": ["古诗词", "李白", "思乡"],
                    "difficulty": "easy"
                },
                {
                    "content": "请默写《春晓》的前两句。",
                    "type": "默写题",
                    "options": [],
                    "answer": "春眠不觉晓，处处闻啼鸟",
                    "knowledge_points": ["古诗词", "默写", "孟浩然"],
                    "difficulty": "easy"
                }
            ]
            
            # 现代文阅读
            modern_reading_questions = [
                {
                    "content": "文章《背影》中，作者通过什么细节表现了父爱？",
                    "type": "简答题",
                    "options": [],
                    "answer": "通过父亲爬月台买橘子的背影，表现了父爱的深沉和无私",
                    "knowledge_points": ["现代文阅读", "朱自清", "父爱"],
                    "difficulty": "medium"
                },
                {
                    "content": "下列句子中，修辞手法运用正确的是：",
                    "type": "选择题",
                    "options": [
                        "月亮像银盘一样挂在天空（比喻）",
                        "风儿轻轻地抚摸着大地（拟人）",
                        "他的声音如雷贯耳（夸张）",
                        "以上都正确"
                    ],
                    "answer": "D",
                    "knowledge_points": ["修辞手法", "比喻", "拟人", "夸张"],
                    "difficulty": "medium"
                }
            ]
            
            # 作文相关
            writing_questions = [
                {
                    "content": "以'我的家乡'为题，写一篇不少于300字的作文。",
                    "type": "作文题",
                    "options": [],
                    "answer": "我的家乡是一个美丽的小城市，有着悠久的历史和丰富的文化。这里的人们勤劳善良，风景如画，是我心中最美好的地方。",
                    "knowledge_points": ["作文", "记叙文", "家乡"],
                    "difficulty": "medium"
                },
                {
                    "content": "议论文的三要素是什么？",
                    "type": "简答题",
                    "options": [],
                    "answer": "论点、论据、论证",
                    "knowledge_points": ["议论文", "写作技巧"],
                    "difficulty": "easy"
                }
            ]
            
            # 文言文相关
            classical_questions = [
                {
                    "content": "解释下列文言文句子：'学而时习之，不亦说乎？'",
                    "type": "翻译题",
                    "options": [],
                    "answer": "学习并且按时复习，不也是很愉快吗？",
                    "knowledge_points": ["文言文", "翻译", "论语"],
                    "difficulty": "medium"
                },
                {
                    "content": "下列文言虚词中，表示转折关系的是：",
                    "type": "选择题",
                    "options": [
                        "而",
                        "之",
                        "其",
                        "于"
                    ],
                    "answer": "A",
                    "knowledge_points": ["文言文", "虚词", "而"],
                    "difficulty": "hard"
                }
            ]
            
            # 组合所有题目
            all_questions = (poetry_questions + modern_reading_questions + 
                           writing_questions + classical_questions)
            
            # 随机选择并添加变化
            for i in range(min(count, len(all_questions))):
                q = all_questions[i % len(all_questions)].copy()
                q["id"] = f"chinese_diverse_{i+1}"
                q["grade"] = grade
                q["grade_level"] = "L4"
                q["subject"] = "语文"
                q["options"] = json.dumps(q["options"], ensure_ascii=False)
                q["knowledge_points"] = json.dumps(q["knowledge_points"], ensure_ascii=False)
                questions.append(q)
        
        return questions

    def save_questions_to_db(self, questions: List[Dict]):
        """保存题目到数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for q in questions:
            try:
                cursor.execute("""
                    INSERT OR REPLACE INTO questions (
                        question_id, subject, grade, grade_level, content, 
                        question_type, options, answer, difficulty, 
                        knowledge_point, hint, source_paper
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    q["id"], q["subject"], q["grade"], q["grade_level"], 
                    q["content"], q["type"], q["options"], q["answer"], 
                    q["difficulty"], q["knowledge_points"], "", "improved_generator"
                ))
            except Exception as e:
                print(f"保存题目失败: {q['id']} - {e}")
        
        conn.commit()
        conn.close()
        print(f"✅ 成功保存 {len(questions)} 道题目到数据库")

    def generate_and_save_all(self):
        """生成并保存所有学科的题目"""
        print("🔄 开始生成多样化题目...")
        
        # 生成各学科题目
        bio_questions = self.generate_diverse_biology_questions("初二", 30)
        eng_questions = self.generate_diverse_english_questions("初二", 30) 
        chinese_questions = self.generate_diverse_chinese_questions("初二", 30)
        
        # 保存到数据库
        self.save_questions_to_db(bio_questions)
        self.save_questions_to_db(eng_questions)
        self.save_questions_to_db(chinese_questions)
        
        print("✅ 所有学科题目生成完成")

if __name__ == "__main__":
    generator = ImprovedQuestionGenerator()
    generator.generate_and_save_all()
