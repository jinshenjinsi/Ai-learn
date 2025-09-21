"""
AI导师对话系统 - 后端API设计
智能对话和内容推荐系统
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import requests
import os
from datetime import datetime
from typing import Dict, List, Any
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from geometry_generator import GeometryGenerator
from competition_problems import CompetitionProblemBank
from adaptive_question_selector import AdaptiveQuestionSelector  # ✅ 新增导入

app = Flask(__name__)
CORS(app)


class AITutorSystem:
    def __init__(self):
        self.conversation_memory = {}
        self.knowledge_base = self.initialize_knowledge_base()
        self.response_templates = self.initialize_response_templates()

    def initialize_knowledge_base(self):
        return {
            'subjects': {
                '数学': {
                    'topics': {
                        'L1': ['基础运算', '简单几何', '应用题'],
                        'L2': ['分数小数', '面积体积', '比例百分数'],
                        'L3': ['代数基础', '平面几何', '函数入门'],
                        'L4': ['函数应用', '立体几何', '统计概率'],
                        'L5': ['微积分', '解析几何', '竞赛数学']
                    }
                },
                '物理': {
                    'topics': {
                        'L3': ['力学基础', '简单运动', '声光现象'],
                        'L4': ['牛顿定律', '电学基础', '光学原理'],
                        'L5': ['电磁学', '热学', '竞赛物理']
                    }
                },
                '化学': {
                    'topics': {
                        'L3': ['化学基础', '元素周期', '化学反应'],
                        'L4': ['有机化学', '无机化学', '化学计算'],
                        'L5': ['物理化学', '竞赛化学', '实验技巧']
                    }
                }
            }
        }

    def initialize_response_templates(self):
        return {
            'greeting': ["你好！我是你的AI导师 👋", "欢迎来到AI自习室 ✨"],
            'encouragement': ["做得很好 👍", "继续加油 💪"],
            'clarification': ["能具体点吗？ 🤔", "我需要更多信息 📝"]
        }


class AITutorAPI:
    def __init__(self):
        self.tutor_system = AITutorSystem()
        self.geometry_generator = GeometryGenerator()
        self.competition_bank = CompetitionProblemBank()
        self.ollama_url = "http://localhost:11434/api/generate"
        self.current_model = "qwen2.5:7b"
        self.available_models = ["qwen2.5:7b", "deepseek-coder:6.7b"]
        self.selector = AdaptiveQuestionSelector()  # ✅ 初始化自适应出题器

    # ------------------ 题目生成核心 ------------------
    def generate_questions(
        self, subject: str, grade: str, count: int, difficulty: str = 'medium', user_id: int = 1
    ) -> List[Dict]:
        """优先从数据库自适应取题，不足时用模板生成"""
        questions = []

        # 1. 数据库自适应出题
        try:
            db_questions = self.selector.select_questions(user_id, subject, grade, limit=count)
            for q in db_questions:
                questions.append({
                    'id': q['question_id'],
                    'type': q.get('question_type', '选择题'),
                    'subject': subject,
                    'grade': grade,
                    'difficulty': q['difficulty'],
                    'topic': q['knowledge_point'],
                    'question': q['content'],
                    'options': q['options'],
                    'answer': q['answer'],
                    'explanation': ''
                })
        except Exception as e:
            print(f"⚠️ 数据库出题失败: {e}")

        # 2. 不足时用模板补充
        if len(questions) < count:
            needed = count - len(questions)
            template_questions = self._generate_by_template(subject, grade, needed, difficulty)
            questions.extend(template_questions)

        # 3. 去重（按题干）
        unique_questions = []
        seen = set()
        for q in questions:
            if q['question'] not in seen:
                seen.add(q['question'])
                unique_questions.append(q)

        return unique_questions[:count]

    def _generate_by_template(self, subject: str, grade: str, count: int, difficulty: str):
        """调用各学科模板"""
        if subject == '数学':
            return self._generate_math_questions(grade, count, difficulty)
        elif subject == '物理':
            return self._generate_physics_questions(grade, count, difficulty)
        elif subject == '化学':
            return self._generate_chemistry_questions(grade, count, difficulty)
        else:
            return self._generate_general_questions(subject, grade, count, difficulty)

    # ------------------ 示例模板（数学） ------------------
    def _generate_math_questions(self, grade: str, count: int, difficulty: str):
        questions = []
        topics = ['二次函数', '几何证明', '概率统计']
        for i in range(count):
            q_type = random.choice(['选择题', '填空题', '判断题', '解答题'])
            topic = random.choice(topics)
            if q_type == '选择题':
                questions.append({
                    'id': f'math_{i+1}',
                    'type': '选择题',
                    'subject': '数学',
                    'grade': grade,
                    'difficulty': difficulty,
                    'topic': topic,
                    'question': f'关于{topic}，下列说法正确的是？',
                    'options': [f'选项A：{topic}概念', f'选项B：{topic}方法', f'选项C：{topic}技巧', f'选项D：错误说法'],
                    'answer': 'A',
                    'explanation': f'考查{topic}基础知识'
                })
            elif q_type == '填空题':
                questions.append({
                    'id': f'math_{i+1}',
                    'type': '填空题',
                    'subject': '数学',
                    'grade': grade,
                    'difficulty': difficulty,
                    'topic': topic,
                    'question': f'请写出{topic}的定义：',
                    'answer': f'{topic}的核心定义…',
                    'explanation': f'考查{topic}概念理解'
                })
            elif q_type == '判断题':
                questions.append({
                    'id': f'math_{i+1}',
                    'type': '判断题',
                    'subject': '数学',
                    'grade': grade,
                    'difficulty': difficulty,
                    'topic': topic,
                    'question': f'{topic}的基本性质是正确的吗？',
                    'answer': '正确',
                    'explanation': f'考查{topic}性质判断'
                })
            else:
                questions.append({
                    'id': f'math_{i+1}',
                    'type': '解答题',
                    'subject': '数学',
                    'grade': grade,
                    'difficulty': difficulty,
                    'topic': topic,
                    'question': f'解答一个关于{topic}的应用题：',
                    'answer': '详细步骤解析…',
                    'explanation': f'考查{topic}综合应用'
                })
        return questions

    # ------------------ 其它学科（示例保留） ------------------
    def _generate_physics_questions(self, grade, count, difficulty):
        return self._generate_general_questions('物理', grade, count, difficulty)

    def _generate_chemistry_questions(self, grade, count, difficulty):
        return self._generate_general_questions('化学', grade, count, difficulty)

    def _generate_general_questions(self, subject, grade, count, difficulty):
        questions = []
        for i in range(count):
            questions.append({
                'id': f'{subject}_{i+1}',
                'type': '选择题',
                'subject': subject,
                'grade': grade,
                'difficulty': difficulty,
                'topic': f'{subject}基础',
                'question': f'关于{subject}，哪项说法正确？',
                'options': [f'A. {subject}基本概念', f'B. {subject}方法', f'C. {subject}技巧', f'D. 错误说法'],
                'answer': 'A',
                'explanation': f'考查{subject}基础知识'
            })
        return questions


# ------------------ Flask 路由 ------------------

ai_tutor_api = AITutorAPI()


@app.route('/api/ai-tutor/generate-questions', methods=['GET'])
def generate_questions_api():
    try:
        subject = request.args.get('subject', '数学')
        grade = request.args.get('grade', '初二')
        count = int(request.args.get('count', 5))
        difficulty = request.args.get('difficulty', 'medium')
        user_id = int(request.args.get('user_id', 1))
        
        # 修复URL编码问题
        if subject:
            import urllib.parse
            subject = urllib.parse.unquote(subject)
            try:
                if not subject.isascii():
                    subject = subject.encode('latin1').decode('utf-8')
            except:
                pass
        
        if grade:
            import urllib.parse
            grade = urllib.parse.unquote(grade)
            try:
                if not grade.isascii():
                    grade = grade.encode('latin1').decode('utf-8')
            except:
                pass

        questions = ai_tutor_api.generate_questions(subject, grade, count, difficulty, user_id)

        return jsonify({
            'success': True,
            'questions': questions if questions else [],
            'total': len(questions) if questions else 0
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'生成题目失败: {e}'}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5001)

