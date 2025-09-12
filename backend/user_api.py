#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户认证API
提供注册、登录、密码重置等接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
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
