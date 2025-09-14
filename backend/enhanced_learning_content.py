#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强学习内容管理系统
使用增强数据库提供真实的学习内容
"""

import sqlite3
import json
from typing import Dict, List, Any, Optional

class EnhancedLearningContentManager:
    def __init__(self, db_path='enhanced_ai_study.db'):
        self.db_path = db_path
    
    def get_content_by_level(self, level: str) -> Optional[Dict[str, Any]]:
        """根据等级获取学习内容"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # 获取该等级的所有课程
            cursor.execute('''
                SELECT * FROM courses 
                WHERE grade_level = ? AND is_active = 1
                ORDER BY subject, chapter, section
            ''', (level,))
            
            courses = cursor.fetchall()
            conn.close()
            
            if not courses:
                return None
            
            # 组织数据结构
            content = self._organize_content_by_subjects(courses, level)
            return content
            
        except Exception as e:
            print(f"❌ 获取学习内容失败: {e}")
            return None
    
    def _organize_content_by_subjects(self, courses: List, level: str) -> Dict[str, Any]:
        """将课程按学科组织"""
        # 获取等级信息
        grade_info = self._get_grade_info(level)
        
        subjects = {}
        
        for course in courses:
            subject = course['subject']
            chapter = course['chapter']
            
            if subject not in subjects:
                subjects[subject] = {
                    'description': self._get_subject_description(subject, level),
                    'topics': {}
                }
            
            # 将章节作为主题
            if chapter not in subjects[subject]['topics']:
                subjects[subject]['topics'][chapter] = {
                    'description': course['content'][:100] + '...' if len(course['content']) > 100 else course['content'],
                    'lessons': [],
                    'progress': 0
                }
            
            # 将课程作为课程
            lesson = {
                'title': course['title'],
                'difficulty': course['difficulty'],
                'duration': course['duration'],
                'course_id': course['course_id'],
                'section': course['section']
            }
            
            subjects[subject]['topics'][chapter]['lessons'].append(lesson)
        
        content = {
            'grade': grade_info['grade'],
            'age_range': grade_info['age_range'],
            'subjects': subjects
        }
        
        return content
    
    def _get_grade_info(self, level: str) -> Dict[str, str]:
        """获取等级信息"""
        grade_mapping = {
            'L1': {'grade': '小学三年级-四年级', 'age_range': '8-9岁'},
            'L2': {'grade': '小学五年级-六年级', 'age_range': '10-11岁'},
            'L3': {'grade': '初中一年级', 'age_range': '12-13岁'},
            'L4': {'grade': '初中二年级', 'age_range': '13-14岁'},
            'L5': {'grade': '初中三年级', 'age_range': '14-15岁'}
        }
        return grade_mapping.get(level, {'grade': '未知年级', 'age_range': '未知年龄'})
    
    def _get_subject_description(self, subject: str, level: str) -> str:
        """获取学科描述"""
        descriptions = {
            '数学': {
                'L1': '基础数学概念和运算',
                'L2': '数学思维和应用',
                'L3': '代数基础、几何初步',
                'L4': '函数概念、几何证明',
                'L5': '综合数学应用'
            },
            '语文': {
                'L1': '基础识字和阅读',
                'L2': '阅读理解、写作基础',
                'L3': '文学欣赏、写作技巧',
                'L4': '文言文阅读、现代文写作',
                'L5': '综合语文素养'
            },
            '英语': {
                'L1': '基础英语单词和句型',
                'L2': '英语听说读写',
                'L3': '英语语法、阅读理解',
                'L4': '英语写作、口语表达',
                'L5': '综合英语应用'
            },
            '物理': {
                'L3': '物理现象和基础概念',
                'L4': '力学、热学基础',
                'L5': '电学、光学、综合应用'
            },
            '化学': {
                'L3': '化学基础概念',
                'L4': '化学元素、化学反应',
                'L5': '有机化学、化学计算'
            }
        }
        
        return descriptions.get(subject, {}).get(level, f'{subject}基础学习')
    
    def get_subjects_by_level(self, level: str) -> List[str]:
        """获取指定等级的所有学科"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT DISTINCT subject FROM courses 
                WHERE grade_level = ? AND is_active = 1
                ORDER BY subject
            ''', (level,))
            
            subjects = [row[0] for row in cursor.fetchall()]
            conn.close()
            
            return subjects
            
        except Exception as e:
            print(f"❌ 获取学科列表失败: {e}")
            return []
    
    def get_learning_plan(self, level: str, subject: str = None) -> Dict[str, Any]:
        """获取学习计划"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            if subject:
                cursor.execute('''
                    SELECT * FROM courses 
                    WHERE grade_level = ? AND subject = ? AND is_active = 1
                    ORDER BY chapter, section
                ''', (level, subject))
            else:
                cursor.execute('''
                    SELECT * FROM courses 
                    WHERE grade_level = ? AND is_active = 1
                    ORDER BY subject, chapter, section
                ''', (level,))
            
            courses = cursor.fetchall()
            conn.close()
            
            # 生成学习计划
            plan = self._generate_learning_plan(courses, level, subject)
            return plan
            
        except Exception as e:
            print(f"❌ 获取学习计划失败: {e}")
            return {}
    
    def _generate_learning_plan(self, courses: List, level: str, subject: str = None) -> Dict[str, Any]:
        """生成学习计划"""
        plan = {
            'level': level,
            'subject': subject or '全部学科',
            'total_courses': len(courses),
            'estimated_duration': sum(course['duration'] for course in courses),
            'weekly_plan': [],
            'subjects': {}
        }
        
        # 按学科分组
        subjects_data = {}
        for course in courses:
            subj = course['subject']
            if subj not in subjects_data:
                subjects_data[subj] = []
            subjects_data[subj].append(course)
        
        plan['subjects'] = subjects_data
        
        # 生成周计划（假设每周学习5天，每天1-2小时）
        weeks = []
        current_week = 1
        current_week_courses = []
        current_week_duration = 0
        
        for course in courses:
            if current_week_duration + course['duration'] > 600:  # 每周最多10小时
                weeks.append({
                    'week': current_week,
                    'courses': current_week_courses,
                    'duration': current_week_duration
                })
                current_week += 1
                current_week_courses = [course]
                current_week_duration = course['duration']
            else:
                current_week_courses.append(course)
                current_week_duration += course['duration']
        
        # 添加最后一周
        if current_week_courses:
            weeks.append({
                'week': current_week,
                'courses': current_week_courses,
                'duration': current_week_duration
            })
        
        plan['weekly_plan'] = weeks
        
        return plan
    
    def get_lessons_by_topic(self, level: str, subject: str, topic: str) -> List[Dict[str, Any]]:
        """获取指定主题的所有课程"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM courses 
                WHERE grade_level = ? AND subject = ? AND chapter = ? AND is_active = 1
                ORDER BY section
            ''', (level, subject, topic))
            
            courses = cursor.fetchall()
            conn.close()
            
            lessons = []
            for course in courses:
                lesson = {
                    'course_id': course['course_id'],
                    'title': course['title'],
                    'section': course['section'],
                    'content': course['content'],
                    'difficulty': course['difficulty'],
                    'duration': course['duration'],
                    'knowledge_points': json.loads(course['knowledge_points']) if course['knowledge_points'] else []
                }
                lessons.append(lesson)
            
            return lessons
            
        except Exception as e:
            print(f"❌ 获取课程列表失败: {e}")
            return []
    
    def get_exercises_by_lesson(self, level: str, subject: str, topic: str, lesson: str) -> List[Dict[str, Any]]:
        """获取指定课程的相关练习题"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # 根据课程信息查找相关题目
            cursor.execute('''
                SELECT q.*, s.step_by_step_solution, s.key_concepts, s.tips
                FROM questions q
                LEFT JOIN solutions s ON q.question_id = s.question_id
                WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ?
                AND q.is_active = 1
                ORDER BY q.difficulty, q.score
                LIMIT 10
            ''', (level, subject, topic))
            
            questions = cursor.fetchall()
            conn.close()
            
            exercises = []
            for question in questions:
                exercise = {
                    'question_id': question['question_id'],
                    'content': question['content'],
                    'question_type': question['question_type'],
                    'options': json.loads(question['options']) if question['options'] else None,
                    'answer': question['answer'],
                    'difficulty': question['difficulty'],
                    'score': question['score'],
                    'estimated_time': question['estimated_time'],
                    'solution': {
                        'step_by_step': question['step_by_step_solution'],
                        'key_concepts': question['key_concepts'],
                        'tips': question['tips']
                    } if question['step_by_step_solution'] else None
                }
                exercises.append(exercise)
            
            return exercises
            
        except Exception as e:
            print(f"❌ 获取练习题失败: {e}")
            return []

# 创建全局实例
enhanced_learning_content = EnhancedLearningContentManager()
