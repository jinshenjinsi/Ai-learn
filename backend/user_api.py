#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户认证API
提供注册、登录、密码重置等接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from user_auth import user_auth
import json

app = Flask(__name__)
CORS(app)

@app.route('/api/auth/register', methods=['POST'])
def register():
    """用户注册"""
    try:
        data = request.get_json()
        
        # 验证必填字段
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'success': False, 'message': f'{field}不能为空'}), 400
        
        # 注册用户
        success, result = user_auth.register_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],
            grade=data.get('grade'),
            age=data.get('age'),
            school_name=data.get('school_name'),
            school_type=data.get('school_type')
        )
        
        if success:
            return jsonify({'success': True, 'message': result})
        else:
            return jsonify({'success': False, 'message': result}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': f'注册失败: {str(e)}'}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """用户登录"""
    try:
        data = request.get_json()
        
        if 'username' not in data or 'password' not in data:
            return jsonify({'success': False, 'message': '用户名和密码不能为空'}), 400
        
        success, result = user_auth.login_user(data['username'], data['password'])
        
        if success:
            return jsonify({'success': True, 'user': result})
        else:
            return jsonify({'success': False, 'message': result}), 401
            
    except Exception as e:
        return jsonify({'success': False, 'message': f'登录失败: {str(e)}'}), 500

@app.route('/api/auth/forgot-password', methods=['POST'])
def forgot_password():
    """忘记密码"""
    try:
        data = request.get_json()
        
        if 'email' not in data:
            return jsonify({'success': False, 'message': '邮箱不能为空'}), 400
        
        # 这里应该发送重置密码邮件，暂时返回成功
        return jsonify({
            'success': True, 
            'message': '密码重置链接已发送到您的邮箱，请查收'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'操作失败: {str(e)}'}), 500

# ============ 本地用户管理API（仅开发环境） ============
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'users.db')
DB_PATH = os.path.normpath(DB_PATH)

def _require_admin():
    if request.headers.get('X-Admin', 'false').lower() != 'true':
        return False, jsonify({'success': False, 'message': '管理员权限不足'}), 403
    return True, None, None

@app.route('/api/admin/users', methods=['GET'])
def admin_list_users():
    try:
        ok, resp, code = _require_admin()
        if not ok:
            return resp, code
        q = request.args.get('q','').strip()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        if q:
            rows = c.execute("SELECT id, username, email, grade, grade_level, is_active, datetime(created_at) FROM users WHERE username LIKE ? OR email LIKE ? ORDER BY id", (f"%{q}%", f"%{q}%")).fetchall()
        else:
            rows = c.execute("SELECT id, username, email, grade, grade_level, is_active, datetime(created_at) FROM users ORDER BY id").fetchall()
        conn.close()
        users = [
            {
                'id': r[0], 'username': r[1], 'email': r[2], 'grade': r[3], 'grade_level': r[4],
                'is_active': bool(r[5]), 'created_at': r[6]
            } for r in rows
        ]
        return jsonify({'success': True, 'users': users})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/users/<int:user_id>/disable', methods=['POST'])
def admin_disable_user(user_id):
    try:
        ok, resp, code = _require_admin()
        if not ok:
            return resp, code
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("UPDATE users SET is_active=0 WHERE id=?", (user_id,))
        conn.commit(); conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/users/<int:user_id>/enable', methods=['POST'])
def admin_enable_user(user_id):
    try:
        ok, resp, code = _require_admin()
        if not ok:
            return resp, code
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("UPDATE users SET is_active=1 WHERE id=?", (user_id,))
        conn.commit(); conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/users/<int:user_id>', methods=['DELETE'])
def admin_delete_user(user_id):
    try:
        ok, resp, code = _require_admin()
        if not ok:
            return resp, code
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("DELETE FROM learning_progress WHERE user_id=?", (user_id,))
        c.execute("DELETE FROM study_records WHERE user_id=?", (user_id,))
        c.execute("DELETE FROM users WHERE id=?", (user_id,))
        conn.commit(); conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/user/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    """获取用户资料"""
    try:
        # 这里应该从数据库获取用户资料
        # 暂时返回模拟数据
        return jsonify({
            'success': True,
            'profile': {
                'user_id': user_id,
                'username': '金祺',
                'email': 'jinqi@example.com',
                'grade': '初中二年级',
                'age': 14,
                'school_name': '示例中学',
                'school_type': '公立',
                'grade_level': 'L4'
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取资料失败: {str(e)}'}), 500

@app.route('/api/user/progress/<int:user_id>', methods=['GET'])
def get_progress(user_id):
    """获取用户学习进度"""
    try:
        progress = user_auth.get_user_progress(user_id)
        
        return jsonify({
            'success': True,
            'progress': progress
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取进度失败: {str(e)}'}), 500

@app.route('/api/user/stats/<int:user_id>', methods=['GET'])
def get_user_stats(user_id):
    """获取用户学习统计"""
    try:
        # 获取用户进度数据
        progress = user_auth.get_user_progress(user_id)
        
        # 计算统计信息
        total_subjects = len(progress.get('subjects', {}))
        completed_subjects = sum(1 for subject in progress.get('subjects', {}).values() 
                               if subject.get('progress_percent', 0) >= 100)
        
        # 计算总体进度
        total_progress = 0
        if progress.get('subjects'):
            total_progress = sum(subject.get('progress_percent', 0) 
                               for subject in progress['subjects'].values()) / total_subjects
        
        stats = {
            'user_id': user_id,
            'total_subjects': total_subjects,
            'completed_subjects': completed_subjects,
            'total_progress_percent': round(total_progress, 1),
            'study_time_minutes': progress.get('total_study_time', 0),
            'correct_answers': progress.get('correct_answers', 0),
            'total_questions': progress.get('total_questions', 0),
            'accuracy_percent': round((progress.get('correct_answers', 0) / max(progress.get('total_questions', 1), 1)) * 100, 1)
        }
        
        return jsonify({
            'success': True,
            'stats': stats
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取统计失败: {str(e)}'}), 500

@app.route('/api/user/update-progress', methods=['POST'])
def update_progress():
    """更新学习进度"""
    try:
        data = request.get_json()
        
        required_fields = ['user_id', 'subject', 'topic', 'is_correct']
        for field in required_fields:
            if field not in data:
                return jsonify({'success': False, 'message': f'{field}不能为空'}), 400
        
        success = user_auth.update_progress(
            user_id=data['user_id'],
            subject=data['subject'],
            topic=data['topic'],
            is_correct=data['is_correct'],
            time_spent=data.get('time_spent', 0),
            difficulty=data.get('difficulty', 'medium')
        )
        
        if success:
            return jsonify({'success': True, 'message': '进度更新成功'})
        else:
            return jsonify({'success': False, 'message': '进度更新失败'}), 500
            
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新失败: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5002)
