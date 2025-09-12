"""
AI自习室软件 - 后端API设计
基于Flask框架的RESTful API设计
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# 模拟数据库
users_db = {}
questions_db = {}
learning_progress = {}

class AIStudyRoomAPI:
    def __init__(self):
        self.initialize_sample_data()
    
    def initialize_sample_data(self):
        """初始化示例数据"""
        # 示例用户数据
        users_db['user_001'] = {
            'id': 'user_001',
            'name': '张三',
            'age': 16,
            'grade': '高一',
            'subjects': ['数学', '物理', '化学'],
            'target_level': '全国竞赛',
            'current_level': 'L3',
            'join_date': '2024-01-15',
            'total_study_time': 45.5,
            'completed_questions': 234,
            'average_accuracy': 0.78
        }
        
        # 示例题目数据
        questions_db = {
            'math': [
                {
                    'id': 'math_001',
                    'question': '已知函数f(x) = x² + 2x + 1，求f(x)的最小值。',
                    'options': ['A. 0', 'B. 1', 'C. -1', 'D. 2'],
                    'correct_answer': 'A',
                    'difficulty': 'medium',
                    'knowledge_points': ['二次函数', '最值问题'],
                    'explanation': 'f(x) = (x+1)²，当x=-1时取得最小值0'
                },
                {
                    'id': 'math_002',
                    'question': '解方程：2x + 3 = 7',
                    'options': ['A. x = 1', 'B. x = 2', 'C. x = 3', 'D. x = 4'],
                    'correct_answer': 'B',
                    'difficulty': 'easy',
                    'knowledge_points': ['一元一次方程'],
                    'explanation': '2x = 7-3 = 4，所以x = 2'
                }
            ],
            'physics': [
                {
                    'id': 'phy_001',
                    'question': '一个物体从静止开始做匀加速直线运动，加速度为2m/s²，求3秒后的速度。',
                    'options': ['A. 3m/s', 'B. 6m/s', 'C. 9m/s', 'D. 12m/s'],
                    'correct_answer': 'B',
                    'difficulty': 'medium',
                    'knowledge_points': ['匀加速直线运动', '运动学'],
                    'explanation': 'v = v₀ + at = 0 + 2×3 = 6m/s'
                }
            ]
        }
        
        # 学习进度数据
        learning_progress['user_001'] = {
            'current_streak': 7,
            'weekly_goal': 20,
            'weekly_progress': 15,
            'weak_areas': ['三角函数', '电磁学'],
            'strong_areas': ['代数运算', '力学基础'],
            'next_review_time': '2024-01-20 14:00:00'
        }

# API路由定义

@app.route('/api/users', methods=['POST'])
def create_user():
    """创建新用户"""
    data = request.json
    user_id = f"user_{len(users_db) + 1:03d}"
    
    # 根据年龄和年级确定学习水平
    age = data.get('age', 10)
    grade = data.get('grade', '小学三年级')
    grade_level = determine_grade_level(age, grade)
    
    user_data = {
        'id': user_id,
        'name': data.get('name'),
        'age': age,
        'grade': grade,
        'school_name': data.get('school_name', ''),
        'school_type': data.get('school_type', 'primary'),
        'subjects': data.get('subjects', []),
        'target_level': data.get('target_level', '基础'),
        'current_level': 'L1',
        'grade_level': grade_level,
        'join_date': datetime.now().strftime('%Y-%m-%d'),
        'total_study_time': 0,
        'completed_questions': 0,
        'average_accuracy': 0
    }
    
    users_db[user_id] = user_data
    learning_progress[user_id] = {
        'current_streak': 0,
        'weekly_goal': get_weekly_goal_by_level(grade_level),
        'weekly_progress': 0,
        'weak_areas': [],
        'strong_areas': [],
        'next_review_time': None
    }
    
    return jsonify({
        'success': True,
        'message': '用户创建成功',
        'user_id': user_id,
        'user_data': user_data,
        'recommended_subjects': get_recommended_subjects_by_grade(grade_level)
    })

@app.route('/api/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """获取用户信息"""
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    return jsonify({
        'success': True,
        'user_data': users_db[user_id]
    })

@app.route('/api/assessment/start', methods=['POST'])
def start_assessment():
    """开始水平测试"""
    data = request.json
    user_id = data.get('user_id')
    subject = data.get('subject', 'math')
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    # 生成测试题目
    test_questions = generate_assessment_questions(subject)
    
    return jsonify({
        'success': True,
        'assessment_id': f"assess_{user_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
        'questions': test_questions,
        'total_questions': len(test_questions),
        'estimated_time': len(test_questions) * 2  # 每题2分钟
    })

@app.route('/api/assessment/submit', methods=['POST'])
def submit_assessment():
    """提交测试答案"""
    data = request.json
    user_id = data.get('user_id')
    answers = data.get('answers', [])
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    # 计算测试结果
    score, level, recommendations = calculate_assessment_result(answers)
    
    # 更新用户水平
    users_db[user_id]['current_level'] = level
    users_db[user_id]['last_assessment'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    return jsonify({
        'success': True,
        'score': score,
        'level': level,
        'recommendations': recommendations,
        'message': f'测试完成！您的水平等级为 {level}'
    })

@app.route('/api/learning/plan', methods=['GET'])
def get_learning_plan():
    """获取个性化学习计划"""
    user_id = request.args.get('user_id')
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    user = users_db[user_id]
    plan = generate_learning_plan(user)
    
    return jsonify({
        'success': True,
        'learning_plan': plan
    })

@app.route('/api/questions/recommend', methods=['GET'])
def recommend_questions():
    """推荐题目"""
    user_id = request.args.get('user_id')
    subject = request.args.get('subject', 'math')
    count = int(request.args.get('count', 10))
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    user = users_db[user_id]
    questions = get_recommended_questions(user, subject, count)
    
    return jsonify({
        'success': True,
        'questions': questions
    })

@app.route('/api/progress/update', methods=['POST'])
def update_progress():
    """更新学习进度"""
    data = request.json
    user_id = data.get('user_id')
    question_id = data.get('question_id')
    is_correct = data.get('is_correct')
    time_spent = data.get('time_spent', 0)
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    # 更新用户统计
    users_db[user_id]['completed_questions'] += 1
    users_db[user_id]['total_study_time'] += time_spent / 60  # 转换为小时
    
    # 更新学习进度
    if user_id in learning_progress:
        learning_progress[user_id]['weekly_progress'] += 1
    
    return jsonify({
        'success': True,
        'message': '进度更新成功',
        'updated_stats': {
            'completed_questions': users_db[user_id]['completed_questions'],
            'total_study_time': users_db[user_id]['total_study_time']
        }
    })

@app.route('/api/progress/stats', methods=['GET'])
def get_progress_stats():
    """获取学习统计"""
    user_id = request.args.get('user_id')
    
    if user_id not in users_db:
        return jsonify({'success': False, 'message': '用户不存在'}), 404
    
    user = users_db[user_id]
    progress = learning_progress.get(user_id, {})
    
    return jsonify({
        'success': True,
        'stats': {
            'total_questions': user['completed_questions'],
            'total_study_time': user['total_study_time'],
            'average_accuracy': user['average_accuracy'],
            'current_level': user['current_level'],
            'current_streak': progress.get('current_streak', 0),
            'weekly_progress': progress.get('weekly_progress', 0),
            'weekly_goal': progress.get('weekly_goal', 20)
        }
    })

# 辅助函数

def generate_assessment_questions(subject):
    """生成测试题目"""
    # 这里应该从数据库或题库中随机选择题目
    # 为了演示，返回示例题目
    sample_questions = [
        {
            'id': 'q1',
            'question': '下列哪个是质数？',
            'options': ['A. 4', 'B. 6', 'C. 7', 'D. 8'],
            'correct_answer': 'C',
            'difficulty': 'easy'
        },
        {
            'id': 'q2',
            'question': '解方程：x² - 4 = 0',
            'options': ['A. x = ±2', 'B. x = ±4', 'C. x = 2', 'D. x = 4'],
            'correct_answer': 'A',
            'difficulty': 'medium'
        }
    ]
    return sample_questions

def calculate_assessment_result(answers):
    """计算测试结果"""
    # 简单的评分算法
    correct_count = sum(1 for answer in answers if answer.get('is_correct', False))
    total_questions = len(answers)
    score = (correct_count / total_questions) * 100 if total_questions > 0 else 0
    
    # 根据分数确定等级
    if score >= 90:
        level = 'L5'
    elif score >= 80:
        level = 'L4'
    elif score >= 70:
        level = 'L3'
    elif score >= 60:
        level = 'L2'
    else:
        level = 'L1'
    
    # 生成建议
    recommendations = []
    if score < 70:
        recommendations.append('建议加强基础知识学习')
    if score >= 80:
        recommendations.append('可以开始挑战更高难度的题目')
    
    return score, level, recommendations

def generate_learning_plan(user):
    """生成学习计划"""
    level = user['current_level']
    subjects = user['subjects']
    
    plan = {
        'daily_goals': {
            'questions_per_day': 20 if level in ['L1', 'L2'] else 30,
            'study_time_minutes': 60 if level in ['L1', 'L2'] else 90,
            'review_previous': True
        },
        'weekly_focus': subjects[:2] if len(subjects) > 2 else subjects,
        'recommended_topics': get_recommended_topics(level),
        'milestones': get_learning_milestones(level)
    }
    
    return plan

def get_recommended_topics(level):
    """获取推荐学习主题"""
    topic_map = {
        'L1': ['基础运算', '简单方程', '几何基础'],
        'L2': ['函数入门', '不等式', '三角函数基础'],
        'L3': ['函数进阶', '立体几何', '概率统计'],
        'L4': ['微积分基础', '解析几何', '数列'],
        'L5': ['竞赛数学', '高等数学', '数学建模']
    }
    return topic_map.get(level, topic_map['L1'])

def get_learning_milestones(level):
    """获取学习里程碑"""
    milestones = {
        'L1': ['完成100道基础题目', '掌握基本运算', '通过L1测试'],
        'L2': ['完成200道题目', '掌握函数概念', '通过L2测试'],
        'L3': ['完成500道题目', '掌握几何证明', '通过L3测试'],
        'L4': ['完成1000道题目', '掌握微积分', '通过L4测试'],
        'L5': ['完成2000道题目', '达到竞赛水平', '通过L5测试']
    }
    return milestones.get(level, milestones['L1'])

def get_recommended_questions(user, subject, count):
    """获取推荐题目"""
    # 这里应该根据用户水平和薄弱环节推荐题目
    # 为了演示，返回示例题目
    return [
        {
            'id': f'rec_{i}',
            'question': f'推荐题目 {i+1} - {subject}',
            'difficulty': 'medium',
            'estimated_time': 3,
            'knowledge_points': ['知识点1', '知识点2']
        }
        for i in range(count)
    ]

def determine_grade_level(age, grade):
    """根据年龄和年级确定学习水平"""
    if age <= 9 or '三年级' in grade:
        return 'L1'
    elif age <= 11 or '四年级' in grade or '五年级' in grade:
        return 'L2'
    elif age <= 13 or '六年级' in grade or '初一' in grade:
        return 'L3'
    elif age <= 15 or '初二' in grade or '初三' in grade:
        return 'L4'
    elif age <= 18 or '高一' in grade or '高二' in grade or '高三' in grade:
        return 'L5'
    else:
        return 'L1'

def get_weekly_goal_by_level(grade_level):
    """根据年级水平获取周目标"""
    goals = {
        'L1': 15,  # 小学低年级：15题/周
        'L2': 20,  # 小学高年级：20题/周
        'L3': 25,  # 初中低年级：25题/周
        'L4': 30,  # 初中高年级：30题/周
        'L5': 40   # 高中阶段：40题/周
    }
    return goals.get(grade_level, 20)

def get_recommended_subjects_by_grade(grade_level):
    """根据年级水平获取推荐学科"""
    subjects = {
        'L1': ['数学', '语文', '科学'],  # 小学低年级
        'L2': ['数学', '语文', '英语', '科学'],  # 小学高年级
        'L3': ['数学', '物理', '化学', '生物', '语文', '英语'],  # 初中低年级
        'L4': ['数学', '物理', '化学', '生物', '语文', '英语'],  # 初中高年级
        'L5': ['数学', '物理', '化学', '生物', '语文', '英语']  # 高中阶段
    }
    return subjects.get(grade_level, ['数学', '语文'])

@app.route('/api/grade/levels', methods=['GET'])
def get_grade_levels():
    """获取所有年级水平信息"""
    grade_levels = [
        {
            'level': 'L1',
            'name': '小学低年级',
            'age_range': '8-9岁',
            'grades': ['小学三年级', '小学四年级'],
            'subjects': ['数学', '语文', '科学'],
            'focus': '基础运算、简单几何、学习兴趣培养',
            'weekly_goal': 15
        },
        {
            'level': 'L2',
            'name': '小学高年级',
            'age_range': '10-11岁',
            'grades': ['小学五年级', '小学六年级'],
            'subjects': ['数学', '语文', '英语', '科学'],
            'focus': '分数小数、应用题、逻辑思维',
            'weekly_goal': 20
        },
        {
            'level': 'L3',
            'name': '初中低年级',
            'age_range': '12-13岁',
            'grades': ['初中一年级'],
            'subjects': ['数学', '物理', '化学', '生物', '语文', '英语'],
            'focus': '代数几何、物理入门、学习方法',
            'weekly_goal': 25
        },
        {
            'level': 'L4',
            'name': '初中高年级',
            'age_range': '14-15岁',
            'grades': ['初中二年级', '初中三年级'],
            'subjects': ['数学', '物理', '化学', '生物', '语文', '英语'],
            'focus': '函数应用、化学基础、竞赛入门',
            'weekly_goal': 30
        },
        {
            'level': 'L5',
            'name': '高中阶段',
            'age_range': '16-18岁',
            'grades': ['高中一年级', '高中二年级', '高中三年级'],
            'subjects': ['数学', '物理', '化学', '生物', '语文', '英语'],
            'focus': '高等数学、竞赛技巧、全国竞赛',
            'weekly_goal': 40
        }
    ]
    
    return jsonify({
        'success': True,
        'grade_levels': grade_levels
    })

@app.route('/api/grade/subjects/<grade_level>', methods=['GET'])
def get_subjects_by_grade(grade_level):
    """根据年级水平获取学科信息"""
    subjects_info = {
        'L1': [
            {'name': '数学', 'topics': ['基础运算', '简单几何', '应用题']},
            {'name': '语文', 'topics': ['拼音', '识字', '简单阅读']},
            {'name': '科学', 'topics': ['自然常识', '简单实验', '观察记录']}
        ],
        'L2': [
            {'name': '数学', 'topics': ['分数小数', '面积体积', '比例百分数']},
            {'name': '语文', 'topics': ['阅读理解', '基础写作', '古诗词']},
            {'name': '英语', 'topics': ['基础词汇', '简单语法', '日常对话']},
            {'name': '科学', 'topics': ['物理现象', '化学变化', '生物观察']}
        ],
        'L3': [
            {'name': '数学', 'topics': ['代数基础', '平面几何', '函数入门']},
            {'name': '物理', 'topics': ['力学基础', '简单运动', '声光现象']},
            {'name': '化学', 'topics': ['化学基础', '元素周期', '化学反应']},
            {'name': '生物', 'topics': ['细胞生物学', '遗传基础', '生态学']},
            {'name': '语文', 'topics': ['文言文', '现代文阅读', '写作技巧']},
            {'name': '英语', 'topics': ['语法结构', '阅读理解', '写作基础']}
        ],
        'L4': [
            {'name': '数学', 'topics': ['函数应用', '立体几何', '统计概率']},
            {'name': '物理', 'topics': ['牛顿定律', '电学基础', '光学原理']},
            {'name': '化学', 'topics': ['有机化学', '无机化学', '化学计算']},
            {'name': '生物', 'topics': ['分子生物学', '遗传学', '进化论']},
            {'name': '语文', 'topics': ['古诗词鉴赏', '现代文学', '议论文写作']},
            {'name': '英语', 'topics': ['高级语法', '阅读理解', '写作技巧']}
        ],
        'L5': [
            {'name': '数学', 'topics': ['微积分', '解析几何', '竞赛数学']},
            {'name': '物理', 'topics': ['电磁学', '热学', '竞赛物理']},
            {'name': '化学', 'topics': ['物理化学', '竞赛化学', '实验技巧']},
            {'name': '生物', 'topics': ['分子生物学', '生态学', '竞赛生物']},
            {'name': '语文', 'topics': ['文学鉴赏', '写作技巧', '文化常识']},
            {'name': '英语', 'topics': ['高级阅读', '写作技巧', '竞赛英语']}
        ]
    }
    
    subjects = subjects_info.get(grade_level, subjects_info['L1'])
    
    return jsonify({
        'success': True,
        'grade_level': grade_level,
        'subjects': subjects
    })

if __name__ == '__main__':
    api = AIStudyRoomAPI()
    app.run(debug=True, port=5000)
