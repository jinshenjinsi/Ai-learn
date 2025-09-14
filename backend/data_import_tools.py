#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI自习室数据导入工具
基于ChatGPT提供的专业数据获取与导入方案
支持教材、视频、题库、解析等数据的批量导入
"""

import sqlite3
import json
import os
import requests
import hashlib
from datetime import datetime
import pandas as pd
from typing import List, Dict, Any, Optional

class DataImportTools:
    def __init__(self, db_path='enhanced_ai_study.db'):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
    
    def __del__(self):
        if hasattr(self, 'conn'):
            self.conn.close()
    
    # ==================== 教材课程导入 ====================
    
    def import_courses_from_excel(self, excel_file: str) -> bool:
        """从Excel文件导入课程数据"""
        try:
            df = pd.read_excel(excel_file)
            success_count = 0
            
            for _, row in df.iterrows():
                course_data = {
                    'subject': row.get('subject', ''),
                    'grade': row.get('grade', ''),
                    'grade_level': row.get('grade_level', 'L3'),
                    'chapter': row.get('chapter', ''),
                    'section': row.get('section', ''),
                    'title': row.get('title', ''),
                    'content': row.get('content', ''),
                    'knowledge_points': json.dumps(row.get('knowledge_points', '').split(',') if row.get('knowledge_points') else []),
                    'difficulty': row.get('difficulty', 'medium'),
                    'duration': int(row.get('duration', 30))
                }
                
                if self._insert_course(course_data):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个课程")
            return True
            
        except Exception as e:
            print(f"❌ 导入课程数据失败: {e}")
            return False
    
    def import_courses_from_text(self, text_files: List[str], subject: str, grade: str) -> bool:
        """从文本文件批量导入课程"""
        try:
            success_count = 0
            
            for file_path in text_files:
                if not os.path.exists(file_path):
                    continue
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # 从文件名提取章节信息
                filename = os.path.basename(file_path)
                chapter = filename.replace('.txt', '').replace('.md', '')
                
                course_data = {
                    'subject': subject,
                    'grade': grade,
                    'grade_level': 'L3',
                    'chapter': chapter,
                    'section': '1.0',
                    'title': chapter,
                    'content': content,
                    'knowledge_points': json.dumps([chapter]),
                    'difficulty': 'medium',
                    'duration': len(content.split()) // 10  # 估算学习时间
                }
                
                if self._insert_course(course_data):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个文本课程")
            return True
            
        except Exception as e:
            print(f"❌ 导入文本课程失败: {e}")
            return False
    
    def _insert_course(self, course_data: Dict[str, Any]) -> bool:
        """插入单个课程数据"""
        try:
            self.cursor.execute('''
                INSERT INTO courses (subject, grade, grade_level, chapter, section, title, content, knowledge_points, difficulty, duration)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                course_data['subject'], course_data['grade'], course_data['grade_level'],
                course_data['chapter'], course_data['section'], course_data['title'],
                course_data['content'], course_data['knowledge_points'],
                course_data['difficulty'], course_data['duration']
            ))
            return True
        except sqlite3.Error as e:
            print(f"插入课程失败: {e}")
            return False
    
    # ==================== 视频课程导入 ====================
    
    def import_video_courses(self, video_data: List[Dict[str, Any]]) -> bool:
        """导入视频课程数据"""
        try:
            success_count = 0
            
            for video in video_data:
                if self._insert_video_course(video):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个视频课程")
            return True
            
        except Exception as e:
            print(f"❌ 导入视频课程失败: {e}")
            return False
    
    def _insert_video_course(self, video_data: Dict[str, Any]) -> bool:
        """插入单个视频课程"""
        try:
            self.cursor.execute('''
                INSERT INTO video_courses (course_id, title, video_url, video_type, ppt_url, duration, teacher_name, teacher_info, description, thumbnail_url)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                video_data.get('course_id'),
                video_data.get('title', ''),
                video_data.get('video_url', ''),
                video_data.get('video_type', 'mp4'),
                video_data.get('ppt_url', ''),
                video_data.get('duration', 0),
                video_data.get('teacher_name', ''),
                video_data.get('teacher_info', ''),
                video_data.get('description', ''),
                video_data.get('thumbnail_url', '')
            ))
            return True
        except sqlite3.Error as e:
            print(f"插入视频课程失败: {e}")
            return False
    
    # ==================== 题库导入 ====================
    
    def import_questions_from_excel(self, excel_file: str) -> bool:
        """从Excel文件导入题目数据"""
        try:
            df = pd.read_excel(excel_file)
            success_count = 0
            
            for _, row in df.iterrows():
                question_data = {
                    'question_id': self._generate_question_id(row.get('subject', ''), row.get('grade', ''), row.get('source', '')),
                    'subject': row.get('subject', ''),
                    'grade': row.get('grade', ''),
                    'grade_level': row.get('grade_level', 'L3'),
                    'source': row.get('source', ''),
                    'exam_year': int(row.get('exam_year', 0)) if row.get('exam_year') else None,
                    'exam_type': row.get('exam_type', ''),
                    'chapter': row.get('chapter', ''),
                    'knowledge_point': row.get('knowledge_point', ''),
                    'question_type': row.get('question_type', ''),
                    'content': row.get('content', ''),
                    'options': json.dumps(row.get('options', '').split('|') if row.get('options') else None),
                    'answer': row.get('answer', ''),
                    'difficulty': row.get('difficulty', 'medium'),
                    'score': int(row.get('score', 1)),
                    'estimated_time': int(row.get('estimated_time', 5))
                }
                
                if self._insert_question(question_data):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个题目")
            return True
            
        except Exception as e:
            print(f"❌ 导入题目数据失败: {e}")
            return False
    
    def import_questions_from_json(self, json_file: str) -> bool:
        """从JSON文件导入题目数据"""
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                questions_data = json.load(f)
            
            success_count = 0
            
            for question in questions_data:
                if self._insert_question(question):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个题目")
            return True
            
        except Exception as e:
            print(f"❌ 导入JSON题目失败: {e}")
            return False
    
    def _generate_question_id(self, subject: str, grade: str, source: str) -> str:
        """生成题目唯一ID"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        content = f"{subject}_{grade}_{source}_{timestamp}"
        hash_id = hashlib.md5(content.encode()).hexdigest()[:8]
        return f"{subject.upper()}_{grade.upper()}_{hash_id}"
    
    def _insert_question(self, question_data: Dict[str, Any]) -> bool:
        """插入单个题目数据"""
        try:
            self.cursor.execute('''
                INSERT INTO questions (question_id, subject, grade, grade_level, source, exam_year, exam_type, chapter, knowledge_point, question_type, content, options, answer, difficulty, score, estimated_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                question_data['question_id'], question_data['subject'], question_data['grade'],
                question_data['grade_level'], question_data['source'], question_data['exam_year'],
                question_data['exam_type'], question_data['chapter'], question_data['knowledge_point'],
                question_data['question_type'], question_data['content'], question_data['options'],
                question_data['answer'], question_data['difficulty'], question_data['score'],
                question_data['estimated_time']
            ))
            return True
        except sqlite3.Error as e:
            print(f"插入题目失败: {e}")
            return False
    
    # ==================== 解析导入 ====================
    
    def import_solutions_from_json(self, json_file: str) -> bool:
        """从JSON文件导入解析数据"""
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                solutions_data = json.load(f)
            
            success_count = 0
            
            for solution in solutions_data:
                if self._insert_solution(solution):
                    success_count += 1
            
            self.conn.commit()
            print(f"✅ 成功导入 {success_count} 个解析")
            return True
            
        except Exception as e:
            print(f"❌ 导入解析数据失败: {e}")
            return False
    
    def _insert_solution(self, solution_data: Dict[str, Any]) -> bool:
        """插入单个解析数据"""
        try:
            self.cursor.execute('''
                INSERT INTO solutions (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, related_questions, video_url, ai_generated, rating)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                solution_data.get('question_id', ''),
                json.dumps(solution_data.get('knowledge_points', [])),
                solution_data.get('step_by_step_solution', ''),
                solution_data.get('key_concepts', ''),
                solution_data.get('common_mistakes', ''),
                solution_data.get('tips', ''),
                json.dumps(solution_data.get('related_questions', [])),
                solution_data.get('video_url', ''),
                solution_data.get('ai_generated', False),
                solution_data.get('rating', 0)
            ))
            return True
        except sqlite3.Error as e:
            print(f"插入解析失败: {e}")
            return False
    
    # ==================== AI生成解析 ====================
    
    def generate_solutions_with_ai(self, question_ids: List[str], ai_api_url: str = "http://localhost:5003/api/ai-tutor/generate-solution") -> bool:
        """使用AI为指定题目生成解析"""
        try:
            success_count = 0
            
            for question_id in question_ids:
                # 获取题目信息
                question_info = self._get_question_info(question_id)
                if not question_info:
                    continue
                
                # 调用AI生成解析
                solution_data = self._call_ai_for_solution(question_info, ai_api_url)
                if solution_data:
                    if self._insert_solution(solution_data):
                        success_count += 1
            
            self.conn.commit()
            print(f"✅ AI成功生成 {success_count} 个解析")
            return True
            
        except Exception as e:
            print(f"❌ AI生成解析失败: {e}")
            return False
    
    def _get_question_info(self, question_id: str) -> Optional[Dict[str, Any]]:
        """获取题目信息"""
        try:
            self.cursor.execute('SELECT * FROM questions WHERE question_id = ?', (question_id,))
            row = self.cursor.fetchone()
            if row:
                return dict(row)
            return None
        except sqlite3.Error as e:
            print(f"获取题目信息失败: {e}")
            return None
    
    def _call_ai_for_solution(self, question_info: Dict[str, Any], ai_api_url: str) -> Optional[Dict[str, Any]]:
        """调用AI API生成解析"""
        try:
            prompt = f"""
            请为以下题目生成详细的解题解析：
            
            学科：{question_info['subject']}
            年级：{question_info['grade']}
            章节：{question_info['chapter']}
            知识点：{question_info['knowledge_point']}
            题型：{question_info['question_type']}
            题目：{question_info['content']}
            答案：{question_info['answer']}
            
            请生成包含以下内容的解析：
            1. 涉及的知识点
            2. 分步骤解题过程
            3. 关键概念
            4. 常见错误
            5. 解题技巧
            
            请以JSON格式返回。
            """
            
            response = requests.post(ai_api_url, json={'prompt': prompt}, timeout=30)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"AI API调用失败: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"调用AI生成解析失败: {e}")
            return None
    
    # ==================== 数据统计和验证 ====================
    
    def get_import_statistics(self) -> Dict[str, int]:
        """获取导入数据统计"""
        try:
            stats = {}
            
            # 统计课程数量
            self.cursor.execute('SELECT COUNT(*) FROM courses')
            stats['courses'] = self.cursor.fetchone()[0]
            
            # 统计视频课程数量
            self.cursor.execute('SELECT COUNT(*) FROM video_courses')
            stats['video_courses'] = self.cursor.fetchone()[0]
            
            # 统计题目数量
            self.cursor.execute('SELECT COUNT(*) FROM questions')
            stats['questions'] = self.cursor.fetchone()[0]
            
            # 统计解析数量
            self.cursor.execute('SELECT COUNT(*) FROM solutions')
            stats['solutions'] = self.cursor.fetchone()[0]
            
            # 按学科统计题目
            self.cursor.execute('SELECT subject, COUNT(*) FROM questions GROUP BY subject')
            stats['questions_by_subject'] = dict(self.cursor.fetchall())
            
            # 按难度统计题目
            self.cursor.execute('SELECT difficulty, COUNT(*) FROM questions GROUP BY difficulty')
            stats['questions_by_difficulty'] = dict(self.cursor.fetchall())
            
            return stats
            
        except Exception as e:
            print(f"获取统计信息失败: {e}")
            return {}
    
    def validate_import_data(self) -> Dict[str, List[str]]:
        """验证导入数据的完整性"""
        issues = {
            'missing_solutions': [],
            'missing_videos': [],
            'invalid_questions': []
        }
        
        try:
            # 检查没有解析的题目
            self.cursor.execute('''
                SELECT q.question_id FROM questions q 
                LEFT JOIN solutions s ON q.question_id = s.question_id 
                WHERE s.question_id IS NULL
            ''')
            issues['missing_solutions'] = [row[0] for row in self.cursor.fetchall()]
            
            # 检查没有视频的课程
            self.cursor.execute('''
                SELECT c.course_id FROM courses c 
                LEFT JOIN video_courses v ON c.course_id = v.course_id 
                WHERE v.course_id IS NULL
            ''')
            issues['missing_videos'] = [row[0] for row in self.cursor.fetchall()]
            
            # 检查无效题目（缺少必要字段）
            self.cursor.execute('''
                SELECT question_id FROM questions 
                WHERE content IS NULL OR content = '' OR answer IS NULL OR answer = ''
            ''')
            issues['invalid_questions'] = [row[0] for row in self.cursor.fetchall()]
            
            return issues
            
        except Exception as e:
            print(f"验证数据失败: {e}")
            return issues

def main():
    """主函数 - 示例用法"""
    print("🚀 AI自习室数据导入工具启动")
    
    # 创建导入工具实例
    import_tool = DataImportTools()
    
    # 显示当前数据统计
    stats = import_tool.get_import_statistics()
    print(f"\n📊 当前数据库统计:")
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    # 验证数据完整性
    issues = import_tool.validate_import_data()
    print(f"\n🔍 数据验证结果:")
    for issue_type, issue_list in issues.items():
        print(f"   {issue_type}: {len(issue_list)} 个问题")
    
    print(f"\n✅ 数据导入工具准备就绪！")
    print(f"📝 使用方法:")
    print(f"   1. import_courses_from_excel('courses.xlsx')")
    print(f"   2. import_questions_from_json('questions.json')")
    print(f"   3. generate_solutions_with_ai(['Q001', 'Q002'])")

if __name__ == "__main__":
    main()
