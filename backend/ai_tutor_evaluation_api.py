#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI导师评测API
提供用户评测、教学建议、学习分析等接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from ai_tutor_evaluation import AITutorEvaluationSystem
import json

app = Flask(__name__)
CORS(app)

evaluator = AITutorEvaluationSystem()

@app.route('/api/ai-tutor/evaluate', methods=['POST'])
def evaluate_user():
    """评测用户学习水平"""
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        subject = data.get('subject', '数学')
        recent_days = data.get('recent_days', 30)
        
        if not user_id:
            return jsonify({'success': False, 'message': '缺少用户ID'}), 400
        
        # 执行评测
        evaluation = evaluator.evaluate_user_performance(user_id, subject, recent_days)
        
        if 'error' in evaluation:
            return jsonify({'success': False, 'message': evaluation['error']}), 500
        
        # 保存评测结果
        evaluator.save_evaluation_result(user_id, subject, evaluation)
        
        return jsonify({
            'success': True,
            'evaluation': evaluation,
            'message': '评测完成'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'评测失败: {str(e)}'}), 500

@app.route('/api/ai-tutor/teaching-plan', methods=['POST'])
def generate_teaching_plan():
    """生成个性化教学计划"""
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        subject = data.get('subject', '数学')
        
        if not user_id:
            return jsonify({'success': False, 'message': '缺少用户ID'}), 400
        
        # 获取用户评测结果
        evaluation = evaluator.evaluate_user_performance(user_id, subject)
        
        if 'error' in evaluation:
            return jsonify({'success': False, 'message': evaluation['error']}), 500
        
        # 生成教学计划
        teaching_plan = generate_personalized_plan(evaluation)
        
        return jsonify({
            'success': True,
            'teaching_plan': teaching_plan,
            'evaluation_summary': {
                'level': evaluation.get('level_assessment', {}).get('name', '未知'),
                'score': evaluation.get('overall_score', 0),
                'strengths': evaluation.get('strengths', []),
                'weaknesses': evaluation.get('weaknesses', [])
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'生成教学计划失败: {str(e)}'}), 500

@app.route('/api/ai-tutor/learning-advice', methods=['GET'])
def get_learning_advice():
    """获取学习建议"""
    try:
        user_id = request.args.get('user_id', type=int)
        subject = request.args.get('subject', '数学')
        
        if not user_id:
            return jsonify({'success': False, 'message': '缺少用户ID'}), 400
        
        # 获取评测结果
        evaluation = evaluator.evaluate_user_performance(user_id, subject)
        
        if 'error' in evaluation:
            return jsonify({'success': False, 'message': evaluation['error']}), 500
        
        # 生成学习建议
        advice = {
            'general_advice': evaluation.get('recommendations', []),
            'teaching_strategy': evaluation.get('teaching_strategy', {}),
            'focus_areas': evaluation.get('weaknesses', [])[:3],
            'strength_areas': evaluation.get('strengths', [])[:3],
            'next_steps': generate_next_steps(evaluation)
        }
        
        return jsonify({
            'success': True,
            'advice': advice
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取学习建议失败: {str(e)}'}), 500

@app.route('/api/ai-tutor/progress-tracking', methods=['GET'])
def track_progress():
    """跟踪学习进度"""
    try:
        user_id = request.args.get('user_id', type=int)
        subject = request.args.get('subject', '数学')
        days = request.args.get('days', 30, type=int)
        
        if not user_id:
            return jsonify({'success': False, 'message': '缺少用户ID'}), 400
        
        # 获取历史评测数据
        import sqlite3
        conn = sqlite3.connect(evaluator.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT evaluation_data, created_at
            FROM evaluation_results
            WHERE user_id = ? AND subject = ?
            ORDER BY created_at DESC
            LIMIT 10
        ''', (user_id, subject))
        
        history = cursor.fetchall()
        conn.close()
        
        # 分析进度趋势
        progress_data = []
        for record in history:
            eval_data = json.loads(record['evaluation_data'])
            progress_data.append({
                'date': record['created_at'],
                'score': eval_data.get('overall_score', 0),
                'level': eval_data.get('level_assessment', {}).get('name', '未知'),
                'accuracy': eval_data.get('accuracy', 0)
            })
        
        # 计算进步趋势
        if len(progress_data) >= 2:
            recent_score = progress_data[0]['score']
            previous_score = progress_data[1]['score']
            improvement = recent_score - previous_score
        else:
            improvement = 0
        
        return jsonify({
            'success': True,
            'progress_data': progress_data,
            'improvement': improvement,
            'trend': 'up' if improvement > 0 else 'down' if improvement < 0 else 'stable'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'跟踪进度失败: {str(e)}'}), 500

def generate_personalized_plan(evaluation: dict) -> dict:
    """生成个性化教学计划"""
    level = evaluation.get('level_assessment', {}).get('level', 'L1')
    weaknesses = evaluation.get('weaknesses', [])
    strengths = evaluation.get('strengths', [])
    
    plan = {
        'level': level,
        'duration_weeks': 4,
        'weekly_goals': [],
        'daily_tasks': [],
        'focus_topics': weaknesses[:3],
        'maintain_topics': strengths[:2]
    }
    
    if level in ['L1', 'L2']:
        plan['weekly_goals'] = [
            "第1周：巩固基础概念，完成基础练习",
            "第2周：提升计算能力，练习中等难度题目",
            "第3周：学习解题方法，尝试综合题目",
            "第4周：综合训练，准备进阶测试"
        ]
        plan['daily_tasks'] = [
            "每天完成10道基础题目",
            "观看1个教学视频",
            "复习前一天错题"
        ]
    elif level in ['L3', 'L4']:
        plan['weekly_goals'] = [
            "第1周：强化薄弱知识点，提升解题技巧",
            "第2周：挑战综合题目，提高应用能力",
            "第3周：学习高级方法，尝试竞赛题目",
            "第4周：综合提升，准备高级测试"
        ]
        plan['daily_tasks'] = [
            "每天完成15道中等难度题目",
            "学习1个解题技巧",
            "分析1道综合题目"
        ]
    else:  # L5
        plan['weekly_goals'] = [
            "第1周：挑战竞赛题目，提升创新思维",
            "第2周：学习高级技巧，尝试创新题目",
            "第3周：综合应用，解决复杂问题",
            "第4周：竞赛准备，达到卓越水平"
        ]
        plan['daily_tasks'] = [
            "每天完成20道高难度题目",
            "学习1个高级技巧",
            "尝试1道创新题目"
        ]
    
    return plan

def generate_next_steps(evaluation: dict) -> list:
    """生成下一步学习建议"""
    level = evaluation.get('level_assessment', {}).get('level', 'L1')
    weaknesses = evaluation.get('weaknesses', [])
    
    next_steps = []
    
    if level in ['L1', 'L2']:
        next_steps.extend([
            "完成基础概念测试",
            "观看相关教学视频",
            "练习基础计算题目"
        ])
    elif level in ['L3', 'L4']:
        next_steps.extend([
            "挑战中等难度题目",
            "学习解题方法总结",
            "练习综合应用题目"
        ])
    else:  # L5
        next_steps.extend([
            "挑战竞赛级别题目",
            "学习高级解题技巧",
            "尝试创新应用题目"
        ])
    
    if weaknesses:
        next_steps.append(f"重点加强: {', '.join(weaknesses[:2])}")
    
    return next_steps

if __name__ == '__main__':
    print("🤖 AI导师评测系统启动中...")
    print("📡 服务地址: http://localhost:5007")
    print("🎯 功能: 用户评测、教学计划、学习建议")
    app.run(host='0.0.0.0', port=5007, debug=True)
