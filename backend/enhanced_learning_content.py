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
        # 使用backend/data目录下的数据库文件
        import os
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        if not os.path.isabs(db_path):
            db_path = os.path.join(backend_dir, 'data', db_path)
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
                ORDER BY subject, course_id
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
                # 课程内容简述
                brief = course['content'] or ''
                if len(brief) > 100:
                    brief = brief[:100] + '...'
                subjects[subject]['topics'][chapter] = {
                    'description': brief,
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
        
        # 对每个学科的章节进行排序
        for subject in subjects:
            # 按章节名称排序（第十一章、第十二章等）
            sorted_topics = {}
            for chapter in sorted(subjects[subject]['topics'].keys(), key=lambda x: self._get_chapter_order(x)):
                sorted_topics[chapter] = subjects[subject]['topics'][chapter]
            subjects[subject]['topics'] = sorted_topics
        
        content = {
            'grade': grade_info['grade'],
            'age_range': grade_info['age_range'],
            'subjects': subjects
        }
        
        return content
    
    def _get_chapter_order(self, chapter: str) -> int:
        """获取章节排序顺序"""
        # 提取章节数字（支持中文数字）
        import re
        match = re.search(r'第([一二三四五六七八九十]+)章', chapter)
        if match:
            chinese_nums = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
            chinese_num = match.group(1)
            if chinese_num in chinese_nums:
                return chinese_nums[chinese_num]
            elif chinese_num.startswith('十') and len(chinese_num) > 1:
                # 处理十一、十二等
                return 10 + chinese_nums.get(chinese_num[1], 0)
            elif chinese_num == '二十':
                return 20
        return 999  # 无法识别的章节排在最后
    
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

    def get_topics_by_subject(self, level: str, subject: str) -> List[str]:
        """获取指定学科的所有主题（章节）"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            # 按最小 course_id 稳定排序，确保与教材编排一致
            cursor.execute('''
                SELECT chapter
                FROM (
                    SELECT chapter, MIN(course_id) AS first_id
                    FROM courses
                    WHERE grade_level = ? AND subject = ? AND is_active = 1
                    GROUP BY chapter
                ) t
                ORDER BY t.first_id
            ''', (level, subject))
            topics = [row[0] for row in cursor.fetchall()]
            conn.close()
            return topics
        except Exception as e:
            print(f"❌ 获取主题失败: {e}")
            return []
    
    def get_learning_plan(self, level: str, subject: str = None) -> Dict[str, Any]:
        """获取学习计划"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            print(f"🔍 查询学习计划: level={level}, subject={subject}")
            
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
            print(f"🔍 查询到 {len(courses)} 门课程")
            
            conn.close()
            
            # 生成学习计划
            plan = self._generate_learning_plan(courses, level, subject)
            print(f"🔍 生成的学习计划: {plan}")
            return plan
            
        except Exception as e:
            print(f"❌ 获取学习计划失败: {e}")
            return {}
    
    def _course_brief(self, row: sqlite3.Row) -> Dict[str, Any]:
        """将Row课程转换为可序列化的精简字典"""
        return {
            'course_id': row['course_id'],
            'subject': row['subject'],
            'chapter': row['chapter'],
            'section': row['section'],
            'title': row['title'],
            'difficulty': row['difficulty'],
            'duration': row['duration']
        }

    def _generate_learning_plan(self, courses: List, level: str, subject: str = None) -> Dict[str, Any]:
        """生成学习计划（保证JSON可序列化）"""
        simple_courses = [self._course_brief(c) for c in courses]
        
        plan = {
            'level': level,
            'subject': subject or '全部学科',
            'total_courses': len(simple_courses),
            'estimated_duration': sum((c.get('duration') or 0) for c in simple_courses),
            'weekly_plan': [],
            'subjects': {}
        }
        
        # 按学科分组，并按course_id排序
        subjects_data: Dict[str, List[Dict[str, Any]]] = {}
        for c in simple_courses:
            subj = c['subject']
            subjects_data.setdefault(subj, []).append(c)
        
        # 对每个学科的课程按course_id排序
        for subj in subjects_data:
            subjects_data[subj].sort(key=lambda x: x.get('course_id', 0))
        
        plan['subjects'] = subjects_data
        
        # 生成周计划（假设每周学习<=600分钟）
        weeks = []
        current_week = 1
        current_week_courses: List[Dict[str, Any]] = []
        current_week_duration = 0
        
        for c in simple_courses:
            duration = c.get('duration') or 0
            if current_week_duration + duration > 600 and current_week_courses:
                weeks.append({
                    'week': current_week,
                    'courses': current_week_courses,
                    'duration': current_week_duration
                })
                current_week += 1
                current_week_courses = [c]
                current_week_duration = duration
            else:
                current_week_courses.append(c)
                current_week_duration += duration
        
        if current_week_courses:
            weeks.append({
                'week': current_week,
                'courses': current_week_courses,
                'duration': current_week_duration
            })
        
        plan['weekly_plan'] = weeks
        return plan
    
    def get_lessons_by_topic(self, level: str, subject: str, topic: str) -> List[Dict[str, Any]]:
        """获取指定主题的所有课程，附带视频资源"""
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
            
            # 预取视频资源
            course_ids = [row['course_id'] for row in courses]
            videos_map: Dict[int, List[Dict[str, Any]]] = {}
            if course_ids:
                qmarks = ','.join('?' for _ in course_ids)
                cursor.execute(f'''
                    SELECT * FROM video_courses 
                    WHERE course_id IN ({qmarks}) AND is_active = 1
                    ORDER BY video_id
                ''', course_ids)
                for v in cursor.fetchall():
                    videos_map.setdefault(v['course_id'], []).append({
                        'title': v['title'],
                        'video_url': v['video_url'],
                        'duration': v['duration'],
                        'teacher': v['teacher_name'],
                        'thumbnail': v['thumbnail_url']
                    })
            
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
                    'knowledge_points': course['knowledge_points'].split(',') if course['knowledge_points'] and course['knowledge_points'].strip() else [],
                    'videos': videos_map.get(course['course_id'], [])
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
                SELECT 
                    q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                    q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                    q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                    MAX(s.step_by_step_solution) AS step_by_step_solution,
                    MAX(s.key_concepts) AS key_concepts,
                    MAX(s.tips) AS tips
                FROM questions q
                LEFT JOIN solutions s ON q.question_id = s.question_id
                WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ? AND q.is_active = 1
                GROUP BY q.question_id
                ORDER BY RANDOM()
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
                    'options': json.loads(question['options']) if question.get('options') else None,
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

    def get_exercises_by_chapter(self, level: str, subject: str, chapter: str, difficulty: Optional[str] = None, limit: int = 10, offset: int = 0, stable: bool = False) -> List[Dict[str, Any]]:
        """获取指定章节的练习题，可按难度筛选与分页

        参数：
        - level/subject/chapter/difficulty：筛选条件
        - limit：每页条数（默认10）
        - offset：偏移量（用于分页）
        - stable：是否使用稳定排序（默认 False 为随机顺序）
        （兼容教材前缀：若含“·”则回退使用后缀章节再次查询）
        """
        try:
            # 规范化输入，去除前后空格，避免 URL 传参中的意外空格
            level = (level or '').strip()
            subject = (subject or '').strip()
            chapter = (chapter or '').strip()
            difficulty = (difficulty or '').strip() if difficulty else None

            # 为了消除重复题目（同内容不同ID），查询时放大抓取量，后续在内存中按 content 去重
            fetch_limit = max(limit * 5, 50)

            def query_with(ch: str) -> List[sqlite3.Row]:
                conn = sqlite3.connect(self.db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                if difficulty:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ? AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, ch, difficulty, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ? AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, ch, difficulty, fetch_limit, offset))
                else:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, ch, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, ch, fetch_limit, offset))
                rows = cursor.fetchall()
                conn.close()
                return rows

            rows = query_with(chapter)
            suffix = None
            if not rows and ('·' in chapter):
                # 回退使用去教材前缀的章节名（例如 “八年级上·第二章 二次根式” -> “第二章 二次根式”）
                suffix = chapter.split('·', 1)[1].strip()
                rows = query_with(suffix)

            # 进一步回退：若仍无结果，尝试 LIKE 模糊匹配章节（包含关系）
            if not rows:
                conn = sqlite3.connect(self.db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                if difficulty:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, chapter, difficulty, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, chapter, difficulty, fetch_limit, offset))
                else:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, chapter, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, chapter, fetch_limit, offset))
                rows = cursor.fetchall()
                conn.close()

            # 若已有 suffix 且仍无结果，尝试使用 suffix 的关键字（最后一个词）进行 LIKE 模糊匹配
            if not rows and suffix:
                keyword = suffix.rsplit(' ', 1)[-1]
                conn = sqlite3.connect(self.db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                if difficulty:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, keyword, difficulty, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.difficulty = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, keyword, difficulty, fetch_limit, offset))
                else:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, keyword, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.chapter LIKE '%' || ? || '%'
                              AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, keyword, fetch_limit, offset))
                rows = cursor.fetchall()
                conn.close()

            # 最后回退：若仍为空，尝试按 subject/level 仅按难度取题（与章节弱绑定，为了不让前端空白）
            if not rows:
                conn = sqlite3.connect(self.db_path)
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                if difficulty:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.is_active = 1 AND q.difficulty = ?
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, difficulty, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.is_active = 1 AND q.difficulty = ?
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, difficulty, fetch_limit, offset))
                else:
                    if stable:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY q.question_id ASC
                            LIMIT ? OFFSET ?
                        ''', (level, subject, fetch_limit, offset))
                    else:
                        cursor.execute('''
                            SELECT 
                                q.question_id, q.subject, q.grade, q.grade_level, q.source, q.exam_year, q.exam_type,
                                q.chapter, q.knowledge_point, q.question_type, q.content, q.options, q.answer,
                                q.difficulty, q.score, q.estimated_time, q.hint, q.is_active,
                                MAX(s.step_by_step_solution) AS step_by_step_solution,
                                MAX(s.key_concepts) AS key_concepts,
                                MAX(s.tips) AS tips
                            FROM questions q
                            LEFT JOIN solutions s ON q.question_id = s.question_id
                            WHERE q.grade_level = ? AND q.subject = ? AND q.is_active = 1
                            GROUP BY q.question_id
                            ORDER BY RANDOM()
                            LIMIT ? OFFSET ?
                        ''', (level, subject, fetch_limit, offset))
                rows = cursor.fetchall()
                conn.close()

            # 在内存中按 content 去重，并裁剪到 limit 条
            seen_contents = set()
            exercises: List[Dict[str, Any]] = []
            for r in rows:
                content = r['content'] or ''
                if content in seen_contents:
                    continue
                seen_contents.add(content)
                exercises.append({
                    'question_id': r['question_id'],
                    'content': content,
                    'question_type': r['question_type'],
                    'options': json.loads(r['options']) if r['options'] else None,
                    'answer': r['answer'],
                    'difficulty': r['difficulty'],
                    'score': r['score'],
                    'estimated_time': r['estimated_time'],
                    'solution': {
                        'step_by_step': r['step_by_step_solution'],
                        'key_concepts': r['key_concepts'],
                        'tips': r['tips']
                    } if r['step_by_step_solution'] else None
                })
                if len(exercises) >= limit:
                    break

            return exercises
        except Exception as e:
            print(f"❌ 获取章节练习题失败: {e}")
            return []

    def get_weekly_schedule(self, level: str, subject: str) -> Dict[str, List[Dict[str, Any]]]:
        """基于课程简单生成一周学习计划（周一到周日）"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM courses 
                WHERE grade_level = ? AND subject = ? AND is_active = 1
                ORDER BY chapter, section
            ''', (level, subject))
            rows = cursor.fetchall()
            conn.close()
            
            days = ['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
            schedule: Dict[str, List[Dict[str, Any]]] = {d: [] for d in days}
            
            for i, r in enumerate(rows):
                day = days[i % 7]
                schedule[day].append({
                    'lesson': r['title'],
                    'duration': r['duration'] or 30,
                    'difficulty': r['difficulty'],
                    'chapter': r['chapter']
                })
            return schedule
        except Exception as e:
            print(f"❌ 生成周学习计划失败: {e}")
            return {}

# 创建全局实例
enhanced_learning_content = EnhancedLearningContentManager()
