#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学习内容API
提供学习内容、计划、进度等接口
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from enhanced_learning_content import enhanced_learning_content
import json

app = Flask(__name__)
CORS(app)

@app.route('/api/learning/content/<level>', methods=['GET'])
def get_content(level):
    """获取指定等级的学习内容"""
    try:
        content = enhanced_learning_content.get_content_by_level(level)
        if not content:
            return jsonify({'success': False, 'message': '未找到该等级的学习内容'}), 404
        
        return jsonify({'success': True, 'content': content})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取内容失败: {str(e)}'}), 500

@app.route('/api/learning/subjects/<level>', methods=['GET'])
def get_subjects(level):
    """获取指定等级的所有学科"""
    try:
        subjects = enhanced_learning_content.get_subjects_by_level(level)
        return jsonify({'success': True, 'subjects': subjects})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取学科失败: {str(e)}'}), 500

@app.route('/api/learning/topics/<level>/<subject>', methods=['GET'])
def get_topics(level, subject):
    """获取指定学科的所有主题"""
    try:
        topics = learning_content.get_topics_by_subject(level, subject)
        return jsonify({'success': True, 'topics': topics})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取主题失败: {str(e)}'}), 500

@app.route('/api/learning/lessons/<level>/<subject>/<topic>', methods=['GET'])
def get_lessons(level, subject, topic):
    """获取指定主题的所有课程"""
    try:
        lessons = enhanced_learning_content.get_lessons_by_topic(level, subject, topic)
        return jsonify({'success': True, 'lessons': lessons})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取课程失败: {str(e)}'}), 500

@app.route('/api/learning/plan/<level>', methods=['GET'])
def get_learning_plan(level):
    """获取学习计划"""
    try:
        subject = request.args.get('subject')
        plan = enhanced_learning_content.get_learning_plan(level, subject)
        if not plan:
            return jsonify({'success': False, 'message': '未找到学习计划'}), 404
        
        return jsonify({'success': True, 'plan': plan})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取学习计划失败: {str(e)}'}), 500

@app.route('/api/learning/schedule/<level>/<subject>', methods=['GET'])
def get_weekly_schedule(level, subject):
    """获取周学习计划"""
    try:
        schedule = learning_content.get_weekly_schedule(level, subject)
        if not schedule:
            return jsonify({'success': False, 'message': '未找到学习计划'}), 404
        
        return jsonify({'success': True, 'schedule': schedule})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取学习计划失败: {str(e)}'}), 500

@app.route('/api/learning/lesson-detail', methods=['POST'])
def get_lesson_detail():
    """获取课程详细信息"""
    try:
        data = request.get_json()
        level = data.get('level')
        subject = data.get('subject')
        topic = data.get('topic')
        lesson_title = data.get('lesson_title')
        
        if not all([level, subject, topic, lesson_title]):
            return jsonify({'success': False, 'message': '缺少必要参数'}), 400
        
        lessons = enhanced_learning_content.get_lessons_by_topic(level, subject, topic)
        lesson_detail = None
        
        for lesson in lessons:
            if lesson['title'] == lesson_title:
                lesson_detail = lesson
                break
        
        if not lesson_detail:
            return jsonify({'success': False, 'message': '未找到课程详情'}), 404
        
        # 生成课程内容
        lesson_content = {
            'title': lesson_detail['title'],
            'difficulty': lesson_detail['difficulty'],
            'duration': lesson_detail['duration'],
            'objectives': [
                f"理解{lesson_detail['title']}的基本概念",
                f"掌握{lesson_detail['title']}的基本方法",
                f"能够运用{lesson_detail['title']}解决实际问题"
            ],
            'content': self._generate_lesson_content(level, subject, topic, lesson_detail),
            'exercises': self._generate_exercises(level, subject, topic, lesson_detail),
            'summary': f"本节课主要学习了{lesson_detail['title']}，通过理论学习和实践练习，帮助学生掌握相关知识和技能。"
        }
        
        return jsonify({'success': True, 'lesson': lesson_content})
    except Exception as e:
        return jsonify({'success': False, 'message': f'获取课程详情失败: {str(e)}'}), 500

def _generate_lesson_content(level, subject, topic, lesson):
    """生成课程内容"""
    content_templates = {
        'L1': {
            '数学': {
                '数的认识': '通过生活中的实例，帮助学生认识数的概念，学会数的读写和比较。',
                '加减法': '通过具体操作和图形，学习加减法的基本概念和运算方法。',
                '乘除法': '通过分组和分配，理解乘除法的意义，掌握乘法口诀。'
            }
        },
        'L4': {
            '数学': {
                '二次根式': '学习二次根式的概念、性质和运算法则，掌握二次根式的化简和运算技巧。',
                '一元二次方程': '掌握一元二次方程的各种解法，包括配方法、公式法和因式分解法。',
                '二次函数': '理解二次函数的概念，掌握二次函数的图像和性质。',
                '几何证明': '学习几何证明的基本方法，掌握三角形、四边形的性质和判定。'
            },
            '物理': {
                '力': '学习力的概念、性质和测量方法，理解重力、弹力、摩擦力的特点。',
                '压强': '掌握压强的概念和计算方法，理解液体压强和大气压强。',
                '浮力': '学习浮力的概念和阿基米德原理，掌握物体浮沉的条件。'
            },
            '化学': {
                '化学方程式': '学习化学方程式的书写规则和配平方法，理解化学反应的本质。',
                '酸碱盐': '掌握酸碱盐的性质和反应规律，理解酸碱中和反应。'
            }
        }
    }
    
    template = content_templates.get(level, {}).get(subject, {}).get(topic, '')
    if template:
        return template
    else:
        return f"本节课将学习{lesson['title']}，通过理论讲解和实践练习，帮助学生掌握相关知识和技能。"

def _generate_exercises(level, subject, topic, lesson):
    """生成练习题"""
    exercise_templates = {
        'L1': {
            '数学': {
                '数的认识': [
                    {'type': '选择题', 'question': '下面哪个数是最大的？', 'options': ['23', '32', '13'], 'answer': '32'},
                    {'type': '填空题', 'question': '45是由___个十和___个一组成的', 'answer': '4,5'}
                ],
                '加减法': [
                    {'type': '计算题', 'question': '25 + 17 = ?', 'answer': '42'},
                    {'type': '应用题', 'question': '小明有25个苹果，又买了17个，一共有多少个？', 'answer': '42个'}
                ]
            }
        },
        'L4': {
            '数学': {
                '二次根式': [
                    {'type': '计算题', 'question': '√12 + √27 = ?', 'answer': '5√3'},
                    {'type': '化简题', 'question': '化简：√(8/2)', 'answer': '2'}
                ],
                '一元二次方程': [
                    {'type': '求解题', 'question': '解方程：x² - 5x + 6 = 0', 'answer': 'x₁ = 2, x₂ = 3'},
                    {'type': '应用题', 'question': '一个数的平方比这个数大6，求这个数', 'answer': '3或-2'}
                ]
            },
            '物理': {
                '力': [
                    {'type': '选择题', 'question': '下列关于重力的说法正确的是？', 'options': ['重力就是地球的吸引力', '重力的方向总是竖直向下', '重力的大小与质量成正比'], 'answer': '重力的方向总是竖直向下'},
                    {'type': '计算题', 'question': '质量为50kg的物体受到的重力是多少？(g=10N/kg)', 'answer': '500N'}
                ]
            }
        }
    }
    
    exercises = exercise_templates.get(level, {}).get(subject, {}).get(topic, [])
    if not exercises:
        exercises = [
            {'type': '选择题', 'question': f'关于{lesson["title"]}，下列说法正确的是？', 'options': ['选项A', '选项B', '选项C'], 'answer': '选项A'},
            {'type': '填空题', 'question': f'请简述{lesson["title"]}的基本概念', 'answer': '参考答案'}
        ]
    
    return exercises

if __name__ == '__main__':
    app.run(debug=True, port=5003)

