#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能出题API
提供基于用户水平的个性化题目生成接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from smart_question_generator import SmartQuestionGenerator
import json

app = Flask(__name__)
CORS(app)

generator = SmartQuestionGenerator()

@app.route('/api/smart-questions/generate', methods=['POST'])
def generate_smart_questions():
    """生成个性化题目"""
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        subject = data.get('subject')
        count = data.get('count', 10)
        grade_level = data.get('grade_level', 'L4')
        
        if not all([user_id, subject]):
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400
        
        # 生成个性化题目
        questions = generator.generate_personalized_questions(
            user_id=user_id,
            subject=subject,
            count=count
        )
        
        # 保存到数据库
        generator.save_generated_questions(questions, subject, grade_level)
        
        return jsonify({
            'success': True,
            'questions': questions,
            'count': len(questions),
            'message': f'成功生成 {len(questions)} 道个性化题目'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'生成题目失败: {str(e)}'}), 500

@app.route('/api/smart-questions/analyze-user', methods=['GET'])
def analyze_user_level():
    """分析用户知识水平"""
    try:
        user_id = request.args.get('user_id', type=int)
        subject = request.args.get('subject')
        
        if not all([user_id, subject]):
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400
        
        # 分析用户水平
        user_level = generator.analyze_user_level(user_id, subject)
        
        return jsonify({
            'success': True,
            'user_level': user_level
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'分析用户水平失败: {str(e)}'}), 500

@app.route('/api/smart-questions/sources', methods=['GET'])
def get_question_sources():
    """获取题目来源信息"""
    try:
        sources = [
            {
                "name": "中考真题库",
                "description": "各地中考真题试卷",
                "coverage": "全国各省市",
                "update_frequency": "每年更新"
            },
            {
                "name": "名校模拟题",
                "description": "重点中学模拟试卷",
                "coverage": "一线城市重点中学",
                "update_frequency": "每月更新"
            },
            {
                "name": "在线教育平台",
                "description": "主流在线教育平台题库",
                "coverage": "全国范围",
                "update_frequency": "实时更新"
            }
        ]
        
        return jsonify({
            'success': True,
            'sources': sources
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取来源信息失败: {str(e)}'}), 500

@app.route('/api/smart-questions/knowledge-points', methods=['GET'])
def get_knowledge_points():
    """获取知识点体系"""
    try:
        subject = request.args.get('subject')
        
        if not subject:
            return jsonify({'success': False, 'message': '缺少学科参数'}), 400
        
        knowledge_points = generator.knowledge_points.get(subject, [])
        
        return jsonify({
            'success': True,
            'subject': subject,
            'knowledge_points': knowledge_points
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取知识点失败: {str(e)}'}), 500

if __name__ == '__main__':
    print("🤖 智能出题系统启动中...")
    print("📡 服务地址: http://localhost:5005")
    print("🎯 功能: 个性化题目生成、用户水平分析")
    app.run(host='0.0.0.0', port=5005, debug=True)
