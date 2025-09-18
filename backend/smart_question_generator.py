#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能出题系统
基于网络试卷分析和用户水平评测的个性化出题引擎
"""

import requests
import json
import sqlite3
import hashlib
import re
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
# import jieba  # 需要安装: pip install jieba
# import numpy as np  # 需要安装: pip install numpy
# from sklearn.feature_extraction.text import TfidfVectorizer  # 需要安装: pip install scikit-learn
# from sklearn.metrics.pairwise import cosine_similarity

# 简化版本，不依赖外部库
import re

class SmartQuestionGenerator:
    def __init__(self, db_path='enhanced_ai_study.db'):
        # 确保使用正确的数据库路径
        import os
        if not os.path.isabs(db_path):
            db_path = os.path.join(os.getcwd(), db_path)
        self.db_path = db_path
        self.question_sources = [
            "https://api.example.com/exams",  # 示例API
            "https://api.education.com/papers",
            # 可以添加更多试卷来源
        ]
        self.knowledge_points = self.load_knowledge_points()
        self.difficulty_levels = ['easy', 'medium', 'hard']
        
    def load_knowledge_points(self) -> Dict[str, List[str]]:
        """加载知识点体系"""
        return {
            "数学": [
                "勾股定理", "二次根式", "一元二次方程", "函数", "几何证明",
                "概率统计", "三角函数", "立体几何", "解析几何"
            ],
            "物理": [
                "机械运动", "力与运动", "压强", "浮力", "功和能",
                "电学基础", "光学", "声学", "热学"
            ],
            "化学": [
                "化学方程式", "原子结构", "化学键", "化学反应", "酸碱盐",
                "有机化学", "化学计算", "实验操作"
            ]
        }
    
    def fetch_exam_papers(self, subject: str, grade: str) -> List[Dict]:
        """从网络获取试卷数据"""
        papers = []
        
        # 模拟从网络获取试卷（实际实现需要真实的API）
        sample_papers = self.generate_sample_papers(subject, grade)
        
        for paper in sample_papers:
            try:
                # 解析试卷结构
                parsed_paper = self.parse_exam_paper(paper)
                papers.append(parsed_paper)
            except Exception as e:
                print(f"解析试卷失败: {e}")
                continue
                
        return papers
    
    def generate_sample_papers(self, subject: str, grade: str) -> List[Dict]:
        """生成示例试卷数据（实际应该从网络获取）"""
        return [
            {
                "title": f"{grade}年级{subject}期中考试试卷",
                "source": "某重点中学",
                "year": "2024",
                "difficulty": "medium",
                "questions": [
                    {
                        "id": "q1",
                        "content": "在直角三角形ABC中，∠C=90°，a=3，b=4，求c的长度。",
                        "type": "选择题",
                        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
                        "answer": "A",
                        "knowledge_points": ["勾股定理"],
                        "difficulty": "easy",
                        "solution": "根据勾股定理：c² = a² + b² = 3² + 4² = 25，所以c = 5"
                    }
                ]
            }
        ]
    
    def parse_exam_paper(self, paper: Dict) -> Dict:
        """解析试卷，提取题目特征"""
        parsed = {
            "title": paper["title"],
            "source": paper["source"],
            "year": paper["year"],
            "difficulty": paper["difficulty"],
            "questions": []
        }
        
        for q in paper["questions"]:
            parsed_question = {
                "content": q["content"],
                "type": q["type"],
                "options": q.get("options", []),
                "answer": q["answer"],
                "knowledge_points": q["knowledge_points"],
                "difficulty": q["difficulty"],
                "solution": q.get("solution", ""),
                "features": self.extract_question_features(q)
            }
            parsed["questions"].append(parsed_question)
            
        return parsed
    
    def extract_question_features(self, question: Dict) -> Dict:
        """提取题目特征"""
        content = question["content"]
        
        # 文本特征
        features = {
            "word_count": len(content),
            "has_formula": bool(re.search(r'[a-zA-Z]+\^?[0-9]*', content)),
            "has_diagram": "图" in content or "形" in content,
            "question_type": question["type"],
            "knowledge_points": question["knowledge_points"],
            "difficulty": question["difficulty"]
        }
        
        # 简单的关键词提取（不依赖jieba）
        words = re.findall(r'[\u4e00-\u9fff]+', content)  # 提取中文字符
        features["keywords"] = [w for w in words if len(w) > 1]
        
        return features
    
    def analyze_user_level(self, user_id: int, subject: str) -> Dict:
        """分析用户知识水平"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 获取用户答题历史
        cursor.execute('''
            SELECT q.knowledge_point, q.difficulty, 
                   CASE WHEN ur.is_correct = 1 THEN 1 ELSE 0 END as correct
            FROM user_study_records ur
            JOIN questions q ON ur.question_id = q.question_id
            WHERE ur.user_id = ? AND q.subject = ?
        ''', (user_id, subject))
        
        records = cursor.fetchall()
        conn.close()
        
        if not records:
            return {"level": "beginner", "weak_points": [], "strong_points": []}
        
        # 分析各知识点掌握情况
        knowledge_scores = {}
        for knowledge_point, difficulty, correct in records:
            if knowledge_point not in knowledge_scores:
                knowledge_scores[knowledge_point] = {"total": 0, "correct": 0}
            knowledge_scores[knowledge_point]["total"] += 1
            knowledge_scores[knowledge_point]["correct"] += correct
        
        # 计算掌握率
        mastery_rates = {}
        for kp, scores in knowledge_scores.items():
            rate = scores["correct"] / scores["total"]
            mastery_rates[kp] = rate
        
        # 识别薄弱点和强项
        weak_points = [kp for kp, rate in mastery_rates.items() if rate < 0.6]
        strong_points = [kp for kp, rate in mastery_rates.items() if rate >= 0.8]
        
        # 确定整体水平（简化版本，不依赖numpy）
        rates = list(mastery_rates.values())
        avg_rate = sum(rates) / len(rates) if rates else 0
        if avg_rate < 0.4:
            level = "beginner"
        elif avg_rate < 0.7:
            level = "intermediate"
        else:
            level = "advanced"
        
        return {
            "level": level,
            "weak_points": weak_points,
            "strong_points": strong_points,
            "mastery_rates": mastery_rates
        }
    
    def generate_personalized_questions(self, user_id: int, subject: str, count: int = 10) -> List[Dict]:
        """生成个性化题目"""
        # 分析用户水平
        user_level = self.analyze_user_level(user_id, subject)
        
        # 获取试卷数据
        papers = self.fetch_exam_papers(subject, "初二")
        
        # 筛选适合的题目
        suitable_questions = []
        for paper in papers:
            for question in paper["questions"]:
                if self.is_question_suitable(question, user_level):
                    suitable_questions.append(question)
        
        # 去重和排序
        unique_questions = self.deduplicate_questions(suitable_questions)
        prioritized_questions = self.prioritize_questions(unique_questions, user_level)
        
        return prioritized_questions[:count]
    
    def is_question_suitable(self, question: Dict, user_level: Dict) -> bool:
        """判断题目是否适合用户"""
        # 检查知识点是否在薄弱点中（优先出题）
        knowledge_points = question.get("knowledge_points", [])
        is_weak_point = any(kp in user_level["weak_points"] for kp in knowledge_points)
        
        # 检查难度是否合适
        difficulty = question.get("difficulty", "medium")
        level = user_level["level"]
        
        if level == "beginner" and difficulty not in ["easy"]:
            return False
        elif level == "intermediate" and difficulty not in ["easy", "medium"]:
            return False
        elif level == "advanced" and difficulty not in ["medium", "hard"]:
            return False
        
        return True
    
    def deduplicate_questions(self, questions: List[Dict]) -> List[Dict]:
        """题目去重"""
        seen = set()
        unique_questions = []
        
        for q in questions:
            # 使用题目内容生成唯一标识
            content_hash = hashlib.md5(q["content"].encode()).hexdigest()
            if content_hash not in seen:
                seen.add(content_hash)
                unique_questions.append(q)
        
        return unique_questions
    
    def prioritize_questions(self, questions: List[Dict], user_level: Dict) -> List[Dict]:
        """题目优先级排序"""
        def priority_score(question):
            score = 0
            knowledge_points = question.get("knowledge_points", [])
            
            # 薄弱点题目优先级高
            if any(kp in user_level["weak_points"] for kp in knowledge_points):
                score += 10
            
            # 难度适中优先
            difficulty = question.get("difficulty", "medium")
            if difficulty == "medium":
                score += 5
            elif difficulty == "easy":
                score += 3
            else:
                score += 1
            
            return score
        
        return sorted(questions, key=priority_score, reverse=True)
    
    def save_generated_questions(self, questions: List[Dict], subject: str, grade_level: str):
        """保存生成的题目到数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for i, q in enumerate(questions):
            question_id = f"SMART_{subject}_{grade_level}_{int(datetime.now().timestamp())}_{i}"
            
            cursor.execute('''
                INSERT OR REPLACE INTO questions 
                (question_id, subject, grade, grade_level, content, options, answer, 
                 difficulty, knowledge_point, question_type, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                question_id,
                subject,
                "初二",
                grade_level,
                q["content"],
                json.dumps(q.get("options", [])),
                q["answer"],
                q["difficulty"],
                ",".join(q.get("knowledge_points", [])),
                q["type"],
                1
            ))
            
            # 保存解答
            if "solution" in q:
                cursor.execute('''
                    INSERT OR REPLACE INTO solutions
                    (question_id, step_by_step_solution, key_concepts, tips)
                    VALUES (?, ?, ?, ?)
                ''', (
                    question_id,
                    q["solution"],
                    ",".join(q.get("knowledge_points", [])),
                    f"智能生成题目 - {q.get('difficulty', 'medium')}难度"
                ))
        
        conn.commit()
        conn.close()
        print(f"已保存 {len(questions)} 道智能生成题目到数据库")

# 使用示例
if __name__ == "__main__":
    generator = SmartQuestionGenerator()
    
    # 为用户生成个性化题目
    questions = generator.generate_personalized_questions(
        user_id=3,  # 金祺的用户ID
        subject="数学",
        count=5
    )
    
    print(f"为用户生成了 {len(questions)} 道个性化题目")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q['content']}")
        print(f"   知识点: {q.get('knowledge_points', [])}")
        print(f"   难度: {q.get('difficulty', 'unknown')}")
        print()
