#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户认证系统
处理用户注册、登录、密码重置等功能
"""

import sqlite3
import hashlib
import secrets
import json
from datetime import datetime, timedelta
from flask import Flask, request, jsonify
import os

class UserAuth:
    def __init__(self, db_path=None):
        # 统一到项目根目录 users.db，避免不同工作目录导致生成多份数据库
        if db_path is None:
            backend_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(backend_dir)
            db_path = os.path.join(project_root, 'users.db')
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建用户表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                grade TEXT,
                age INTEGER,
                school_name TEXT,
                school_type TEXT,
                grade_level TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        ''')

        # 确保存在 is_admin 字段（SQLite 不支持 IF NOT EXISTS，使用 PRAGMA 检查）
        cursor.execute("PRAGMA table_info(users)")
        columns = [row[1] for row in cursor.fetchall()]
        if 'is_admin' not in columns:
            try:
                cursor.execute("ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT 0")
            except Exception:
                pass
        
        # 创建学习进度表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS learning_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                subject TEXT,
                topic TEXT,
                progress_percent REAL DEFAULT 0,
                last_studied TIMESTAMP,
                total_time INTEGER DEFAULT 0,
                questions_answered INTEGER DEFAULT 0,
                correct_answers INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # 创建学习记录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS study_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                subject TEXT,
                topic TEXT,
                question_id TEXT,
                is_correct BOOLEAN,
                time_spent INTEGER,
                difficulty TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()

        # 创建默认管理员账号（仅本地开发）：username=admin, password=admin123
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM users WHERE username='admin'")
            exists = cursor.fetchone()
            if not exists:
                password_hash, salt = self.hash_password('admin123')
                cursor.execute('''
                    INSERT INTO users (username, email, password_hash, salt, grade, age, school_name, school_type, grade_level, is_active, is_admin)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    'admin', 'admin@local.dev', password_hash, salt,
                    '管理员', None, None, None, 'L5', 1, 1
                ))
                conn.commit()
            conn.close()
        except Exception:
            # 本地初始化失败不影响主流程
            pass
    
    def hash_password(self, password, salt=None):
        """密码哈希"""
        if salt is None:
            salt = secrets.token_hex(16)
        password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return password_hash.hex(), salt
    
    def verify_password(self, password, password_hash, salt):
        """验证密码"""
        test_hash, _ = self.hash_password(password, salt)
        return test_hash == password_hash
    
    def register_user(self, username, email, password, grade=None, age=None, school_name=None, school_type=None):
        """用户注册"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 检查用户名和邮箱是否已存在
            cursor.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
            if cursor.fetchone():
                conn.close()
                return False, "用户名或邮箱已存在"
            
            # 确定年级等级
            grade_level = self.determine_grade_level(grade, age)
            
            # 哈希密码
            password_hash, salt = self.hash_password(password)
            
            # 插入用户
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, salt, grade, age, school_name, school_type, grade_level)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (username, email, password_hash, salt, grade, age, school_name, school_type, grade_level))
            
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return True, f"注册成功！用户ID: {user_id}"
            
        except Exception as e:
            return False, f"注册失败: {str(e)}"
    
    def login_user(self, username, password):
        """用户登录"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 查找用户
            cursor.execute('''
                SELECT id, username, email, password_hash, salt, grade, age, school_name, school_type, grade_level, COALESCE(is_admin, 0)
                FROM users WHERE username = ? AND is_active = 1
            ''', (username,))
            
            user = cursor.fetchone()
            if not user:
                conn.close()
                return False, "用户名或密码错误"
            
            user_id, username, email, password_hash, salt, grade, age, school_name, school_type, grade_level, is_admin = user
            
            # 验证密码
            if not self.verify_password(password, password_hash, salt):
                conn.close()
                return False, "用户名或密码错误"
            
            # 更新最后登录时间
            cursor.execute('UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?', (user_id,))
            conn.commit()
            conn.close()
            
            return True, {
                'id': user_id,
                'user_id': user_id,
                'username': username,
                'email': email,
                'grade': grade,
                'age': age,
                'school_name': school_name,
                'school_type': school_type,
                'grade_level': grade_level,
                'is_admin': bool(is_admin)
            }
            
        except Exception as e:
            return False, f"登录失败: {str(e)}"
    
    def determine_grade_level(self, grade, age):
        """根据年级和年龄确定等级"""
        if not grade and not age:
            return 'L2'  # 默认等级
        
        # 根据年级确定等级
        grade_mapping = {
            '小学三年级': 'L1', '小学四年级': 'L1',
            '小学五年级': 'L2', '小学六年级': 'L2',
            '初中一年级': 'L3', '初中二年级': 'L4', '初中三年级': 'L4',
            '高中一年级': 'L5', '高中二年级': 'L5', '高中三年级': 'L5'
        }
        
        if grade in grade_mapping:
            return grade_mapping[grade]
        
        # 根据年龄确定等级
        if age:
            if age <= 9:
                return 'L1'
            elif age <= 11:
                return 'L2'
            elif age <= 13:
                return 'L3'
            elif age <= 15:
                return 'L4'
            else:
                return 'L5'
        
        return 'L2'  # 默认等级
    
    def get_user_progress(self, user_id):
        """获取用户学习进度"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 获取各科目进度
            cursor.execute('''
                SELECT subject, topic, progress_percent, last_studied, total_time, questions_answered, correct_answers
                FROM learning_progress WHERE user_id = ?
                ORDER BY subject, topic
            ''', (user_id,))
            
            progress = {}
            for row in cursor.fetchall():
                subject, topic, percent, last_studied, total_time, questions, correct = row
                if subject not in progress:
                    progress[subject] = {
                        'overall_progress': 0,
                        'topics': [],
                        'total_time': 0,
                        'questions_answered': 0,
                        'correct_answers': 0
                    }
                
                progress[subject]['topics'].append({
                    'topic': topic,
                    'progress': percent,
                    'last_studied': last_studied
                })
                progress[subject]['total_time'] += total_time or 0
                progress[subject]['questions_answered'] += questions or 0
                progress[subject]['correct_answers'] += correct or 0
            
            # 计算各科目总体进度
            for subject in progress:
                if progress[subject]['topics']:
                    total_progress = sum(topic['progress'] for topic in progress[subject]['topics'])
                    progress[subject]['overall_progress'] = total_progress / len(progress[subject]['topics'])
            
            conn.close()
            return progress
            
        except Exception as e:
            return {}
    
    def update_progress(self, user_id, subject, topic, is_correct, time_spent, difficulty='medium'):
        """更新学习进度"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 更新或插入学习进度
            cursor.execute('''
                INSERT OR REPLACE INTO learning_progress 
                (user_id, subject, topic, progress_percent, last_studied, total_time, questions_answered, correct_answers)
                VALUES (?, ?, ?, 
                    COALESCE((SELECT progress_percent FROM learning_progress WHERE user_id = ? AND subject = ? AND topic = ?), 0) + ?,
                    CURRENT_TIMESTAMP,
                    COALESCE((SELECT total_time FROM learning_progress WHERE user_id = ? AND subject = ? AND topic = ?), 0) + ?,
                    COALESCE((SELECT questions_answered FROM learning_progress WHERE user_id = ? AND subject = ? AND topic = ?), 0) + 1,
                    COALESCE((SELECT correct_answers FROM learning_progress WHERE user_id = ? AND subject = ? AND topic = ?), 0) + ?
                )
            ''', (user_id, subject, topic, user_id, subject, topic, 2 if is_correct else 0,
                  user_id, subject, topic, time_spent,
                  user_id, subject, topic,
                  user_id, subject, topic, 1 if is_correct else 0))
            
            # 记录学习记录
            cursor.execute('''
                INSERT INTO study_records (user_id, subject, topic, is_correct, time_spent, difficulty)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (user_id, subject, topic, is_correct, time_spent, difficulty))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            return False

# 创建全局实例
user_auth = UserAuth()
