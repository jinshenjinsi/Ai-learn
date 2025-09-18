#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI导师评测系统
集成用户交互、学科解读、能力评测三大功能
"""

import sqlite3
import json
import time
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import hashlib

class AITutorEvaluationSystem:
    def __init__(self, db_path='enhanced_ai_study.db'):
        self.db_path = db_path
        self.evaluation_models = self.initialize_evaluation_models()
        self.teaching_strategies = self.initialize_teaching_strategies()
    
    def initialize_evaluation_models(self) -> Dict:
        """初始化评测模型"""
        return {
            "数学": {
                "knowledge_dimensions": [
                    "概念理解", "计算能力", "逻辑推理", "空间想象", 
                    "问题解决", "创新思维", "数学表达"
                ],
                "difficulty_levels": {
                    "L1": {"name": "基础", "score_range": (0, 40)},
                    "L2": {"name": "提高", "score_range": (40, 60)},
                    "L3": {"name": "熟练", "score_range": (60, 80)},
                    "L4": {"name": "优秀", "score_range": (80, 95)},
                    "L5": {"name": "卓越", "score_range": (95, 100)}
                },
                "evaluation_criteria": {
                    "概念理解": {
                        "权重": 0.25,
                        "评估方法": "概念题正确率 + 概念应用能力"
                    },
                    "计算能力": {
                        "权重": 0.20,
                        "评估方法": "计算题正确率 + 计算速度"
                    },
                    "逻辑推理": {
                        "权重": 0.20,
                        "评估方法": "证明题正确率 + 推理步骤完整性"
                    },
                    "空间想象": {
                        "权重": 0.15,
                        "评估方法": "几何题正确率 + 空间题表现"
                    },
                    "问题解决": {
                        "权重": 0.20,
                        "评估方法": "应用题正确率 + 解题策略多样性"
                    }
                }
            },
            "物理": {
                "knowledge_dimensions": [
                    "概念理解", "实验能力", "计算能力", "逻辑推理",
                    "现象分析", "模型建立", "创新应用"
                ],
                "difficulty_levels": {
                    "L3": {"name": "基础", "score_range": (0, 40)},
                    "L4": {"name": "提高", "score_range": (40, 60)},
                    "L5": {"name": "熟练", "score_range": (60, 80)},
                    "L6": {"name": "优秀", "score_range": (80, 95)},
                    "L7": {"name": "卓越", "score_range": (95, 100)}
                }
            }
        }
    
    def initialize_teaching_strategies(self) -> Dict:
        """初始化教学策略"""
        return {
            "beginner": {
                "approach": "基础巩固型",
                "focus": ["概念理解", "基础计算"],
                "methods": ["概念讲解", "例题演示", "基础练习"],
                "pace": "慢节奏，重复强化"
            },
            "intermediate": {
                "approach": "能力提升型", 
                "focus": ["方法掌握", "题型训练"],
                "methods": ["方法总结", "变式训练", "错题分析"],
                "pace": "中等节奏，重点突破"
            },
            "advanced": {
                "approach": "综合应用型",
                "focus": ["综合运用", "创新思维"],
                "methods": ["综合题训练", "竞赛题目", "创新应用"],
                "pace": "快节奏，挑战提升"
            }
        }
    
    def evaluate_user_performance(self, user_id: int, subject: str, recent_days: int = 30) -> Dict:
        """综合评测用户表现"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # 获取用户基本信息
            cursor.execute('SELECT grade_level, username FROM users WHERE id = ?', (user_id,))
            user_info = cursor.fetchone()
            if not user_info:
                return {"error": "用户不存在"}
            
            grade_level = user_info['grade_level']
            username = user_info['username']
            print(f"用户信息: {username}, 年级: {grade_level}")
            
            # 获取答题记录
            since_date = (datetime.now() - timedelta(days=recent_days)).isoformat()
            cursor.execute('''
                SELECT 
                    q.difficulty, q.knowledge_point, q.question_type, q.score,
                    ur.is_correct, ur.time_spent, ur.created_at
                FROM user_study_records ur
                JOIN questions q ON ur.question_id = q.question_id
                WHERE ur.user_id = ? AND q.subject = ? AND ur.created_at >= ?
                ORDER BY ur.created_at DESC
            ''', (user_id, subject, since_date))
            
            records = cursor.fetchall()
            conn.close()
            
            print(f"找到 {len(records)} 条答题记录")
            
            if not records:
                return self.generate_initial_evaluation(subject, grade_level)
            
            # 分析答题数据
            evaluation = self.analyze_performance_data(records, subject, grade_level)
            evaluation['user_info'] = {
                'user_id': user_id,
                'username': username,
                'grade_level': grade_level,
                'subject': subject
            }
            
            return evaluation
            
        except Exception as e:
            return {"error": f"评测失败: {str(e)}"}
    
    def analyze_performance_data(self, records: List, subject: str, grade_level: str) -> Dict:
        """分析答题数据"""
        if subject not in self.evaluation_models:
            subject = "数学"  # 默认使用数学模型
        
        model = self.evaluation_models[subject]
        
        # 基础统计
        total_questions = len(records)
        correct_answers = sum(1 for r in records if r['is_correct'])
        accuracy = correct_answers / total_questions if total_questions > 0 else 0
        
        # 难度分析
        difficulty_stats = {}
        for difficulty in ['easy', 'medium', 'hard']:
            diff_records = [r for r in records if r['difficulty'] == difficulty]
            if diff_records:
                diff_correct = sum(1 for r in diff_records if r['is_correct'])
                difficulty_stats[difficulty] = {
                    'total': len(diff_records),
                    'correct': diff_correct,
                    'accuracy': diff_correct / len(diff_records)
                }
        
        # 知识点分析
        knowledge_analysis = {}
        for record in records:
            kp = record['knowledge_point']
            if kp:
                kps = kp.split(',')
                for kp_name in kps:
                    kp_name = kp_name.strip()
                    if kp_name not in knowledge_analysis:
                        knowledge_analysis[kp_name] = {'total': 0, 'correct': 0}
                    knowledge_analysis[kp_name]['total'] += 1
                    if record['is_correct']:
                        knowledge_analysis[kp_name]['correct'] += 1
        
        # 计算知识点掌握率
        for kp in knowledge_analysis:
            total = knowledge_analysis[kp]['total']
            correct = knowledge_analysis[kp]['correct']
            knowledge_analysis[kp]['mastery_rate'] = correct / total if total > 0 else 0
        
        # 时间分析
        time_records = [r for r in records if r['time_spent'] and r['time_spent'] > 0]
        avg_time = sum(r['time_spent'] for r in time_records) / len(time_records) if time_records else 0
        
        # 综合评分
        overall_score = self.calculate_overall_score(accuracy, difficulty_stats, knowledge_analysis)
        level_assessment = self.assess_ability_level(overall_score, model['difficulty_levels'])
        
        # 生成评测报告
        evaluation = {
            'overall_score': overall_score,
            'level_assessment': level_assessment,
            'accuracy': accuracy,
            'total_questions': total_questions,
            'correct_answers': correct_answers,
            'difficulty_analysis': difficulty_stats,
            'knowledge_analysis': knowledge_analysis,
            'time_analysis': {
                'average_time': avg_time,
                'time_efficiency': self.assess_time_efficiency(avg_time, grade_level)
            },
            'strengths': self.identify_strengths(knowledge_analysis),
            'weaknesses': self.identify_weaknesses(knowledge_analysis),
            'recommendations': self.generate_recommendations(level_assessment, knowledge_analysis),
            'teaching_strategy': self.get_teaching_strategy(level_assessment['level'])
        }
        
        return evaluation
    
    def calculate_overall_score(self, accuracy: float, difficulty_stats: Dict, knowledge_analysis: Dict) -> float:
        """计算综合评分"""
        # 基础准确率权重 40%
        base_score = accuracy * 40
        
        # 难度表现权重 30%
        difficulty_score = 0
        if 'hard' in difficulty_stats:
            difficulty_score += difficulty_stats['hard']['accuracy'] * 15
        if 'medium' in difficulty_stats:
            difficulty_score += difficulty_stats['medium']['accuracy'] * 10
        if 'easy' in difficulty_stats:
            difficulty_score += difficulty_stats['easy']['accuracy'] * 5
        
        # 知识点掌握权重 30%
        knowledge_score = 0
        if knowledge_analysis:
            mastery_rates = [kp['mastery_rate'] for kp in knowledge_analysis.values()]
            avg_mastery = sum(mastery_rates) / len(mastery_rates)
            knowledge_score = avg_mastery * 30
        
        return min(100, base_score + difficulty_score + knowledge_score)
    
    def assess_ability_level(self, score: float, difficulty_levels: Dict) -> Dict:
        """评估能力等级"""
        for level, info in difficulty_levels.items():
            min_score, max_score = info['score_range']
            if min_score <= score <= max_score:
                return {
                    'level': level,
                    'name': info['name'],
                    'score': score,
                    'description': self.get_level_description(level, score)
                }
        
        # 默认返回最高等级
        return {
            'level': 'L5',
            'name': '卓越',
            'score': score,
            'description': '表现优异，具备竞赛水平'
        }
    
    def get_level_description(self, level: str, score: float) -> str:
        """获取等级描述"""
        descriptions = {
            'L1': f'基础阶段 (得分: {score:.1f}) - 需要加强基础概念学习',
            'L2': f'提高阶段 (得分: {score:.1f}) - 基础较好，需要提升解题能力',
            'L3': f'熟练阶段 (得分: {score:.1f}) - 掌握较好，可以挑战综合题目',
            'L4': f'优秀阶段 (得分: {score:.1f}) - 能力优秀，可以尝试竞赛题目',
            'L5': f'卓越阶段 (得分: {score:.1f}) - 表现卓越，具备竞赛水平'
        }
        return descriptions.get(level, f'当前得分: {score:.1f}')
    
    def identify_strengths(self, knowledge_analysis: Dict) -> List[str]:
        """识别优势知识点"""
        strengths = []
        for kp, data in knowledge_analysis.items():
            if data['mastery_rate'] >= 0.8 and data['total'] >= 3:
                strengths.append(kp)
        return strengths[:5]  # 返回前5个优势点
    
    def identify_weaknesses(self, knowledge_analysis: Dict) -> List[str]:
        """识别薄弱知识点"""
        weaknesses = []
        for kp, data in knowledge_analysis.items():
            if data['mastery_rate'] < 0.6 and data['total'] >= 2:
                weaknesses.append(kp)
        return weaknesses[:5]  # 返回前5个薄弱点
    
    def generate_recommendations(self, level_assessment: Dict, knowledge_analysis: Dict) -> List[str]:
        """生成学习建议"""
        recommendations = []
        level = level_assessment['level']
        
        if level in ['L1', 'L2']:
            recommendations.extend([
                "建议加强基础概念学习，多做基础题目",
                "重点练习计算题，提高计算准确性",
                "建议观看相关教学视频，加深理解"
            ])
        elif level in ['L3', 'L4']:
            recommendations.extend([
                "可以挑战中等难度题目，提升解题能力",
                "建议学习多种解题方法，拓宽思路",
                "可以尝试综合题目，提高应用能力"
            ])
        else:  # L5
            recommendations.extend([
                "可以挑战竞赛题目，进一步提升",
                "建议学习高级解题技巧",
                "可以尝试创新题目，培养创新思维"
            ])
        
        # 基于薄弱点添加具体建议
        weaknesses = self.identify_weaknesses(knowledge_analysis)
        if weaknesses:
            recommendations.append(f"重点加强以下知识点: {', '.join(weaknesses[:3])}")
        
        return recommendations
    
    def get_teaching_strategy(self, level: str) -> Dict:
        """获取教学策略"""
        level_mapping = {
            'L1': 'beginner',
            'L2': 'beginner', 
            'L3': 'intermediate',
            'L4': 'intermediate',
            'L5': 'advanced'
        }
        
        strategy_key = level_mapping.get(level, 'intermediate')
        return self.teaching_strategies[strategy_key]
    
    def assess_time_efficiency(self, avg_time: float, grade_level: str) -> str:
        """评估时间效率"""
        # 根据年级设定合理时间标准
        time_standards = {
            'L3': 3,  # 3分钟/题
            'L4': 4,  # 4分钟/题
            'L5': 5   # 5分钟/题
        }
        
        standard = time_standards.get(grade_level, 4)
        
        if avg_time <= standard * 0.7:
            return "优秀"
        elif avg_time <= standard:
            return "良好"
        elif avg_time <= standard * 1.5:
            return "一般"
        else:
            return "需要提升"
    
    def generate_initial_evaluation(self, subject: str, grade_level: str) -> Dict:
        """生成初始评测（无答题记录时）"""
        return {
            'overall_score': 0,
            'level_assessment': {
                'level': 'L1',
                'name': '基础',
                'score': 0,
                'description': '暂无答题记录，建议先完成基础测试'
            },
            'accuracy': 0,
            'total_questions': 0,
            'correct_answers': 0,
            'difficulty_analysis': {},
            'knowledge_analysis': {},
            'time_analysis': {
                'average_time': 0,
                'time_efficiency': '未知'
            },
            'strengths': [],
            'weaknesses': [],
            'recommendations': [
                "建议先完成入门测试，了解当前水平",
                "可以从基础题目开始练习",
                "建议观看相关教学视频"
            ],
            'teaching_strategy': self.teaching_strategies['beginner']
        }
    
    def save_evaluation_result(self, user_id: int, subject: str, evaluation: Dict):
        """保存评测结果"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 创建评测结果表（如果不存在）
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS evaluation_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    subject TEXT,
                    evaluation_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 保存评测结果
            cursor.execute('''
                INSERT INTO evaluation_results (user_id, subject, evaluation_data)
                VALUES (?, ?, ?)
            ''', (user_id, subject, json.dumps(evaluation, ensure_ascii=False)))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"保存评测结果失败: {e}")

# 使用示例
if __name__ == "__main__":
    evaluator = AITutorEvaluationSystem()
    
    # 评测用户表现
    evaluation = evaluator.evaluate_user_performance(
        user_id=3,  # 金祺的用户ID
        subject="数学",
        recent_days=30
    )
    
    print("=== AI导师评测报告 ===")
    print(f"用户: {evaluation.get('user_info', {}).get('username', '未知')}")
    print(f"学科: {evaluation.get('user_info', {}).get('subject', '未知')}")
    print(f"综合得分: {evaluation.get('overall_score', 0):.1f}")
    print(f"能力等级: {evaluation.get('level_assessment', {}).get('name', '未知')}")
    print(f"准确率: {evaluation.get('accuracy', 0):.1%}")
    print(f"优势: {', '.join(evaluation.get('strengths', []))}")
    print(f"薄弱点: {', '.join(evaluation.get('weaknesses', []))}")
    print("学习建议:")
    for rec in evaluation.get('recommendations', []):
        print(f"- {rec}")
