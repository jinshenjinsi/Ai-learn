"""
AI导师对话系统 - 后端API设计
智能对话和内容推荐系统
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import re
import requests
import os
from datetime import datetime
from typing import Dict, List, Any
from geometry_generator import GeometryGenerator
from competition_problems import CompetitionProblemBank

app = Flask(__name__)
CORS(app)

class AITutorSystem:
    def __init__(self):
        self.conversation_memory = {}
        self.knowledge_base = self.initialize_knowledge_base()
        self.response_templates = self.initialize_response_templates()
    
    def initialize_knowledge_base(self):
        """初始化知识库"""
        return {
            'subjects': {
                '数学': {
                    'topics': {
                        'L1': ['基础运算', '简单几何', '应用题'],
                        'L2': ['分数小数', '面积体积', '比例百分数'],
                        'L3': ['代数基础', '平面几何', '函数入门'],
                        'L4': ['函数应用', '立体几何', '统计概率'],
                        'L5': ['微积分', '解析几何', '竞赛数学']
                    },
                    'resources': {
                        'L1': ['基础运算练习', '几何图形认识', '简单应用题'],
                        'L2': ['分数运算', '面积计算', '百分数应用'],
                        'L3': ['代数表达式', '几何证明', '函数概念'],
                        'L4': ['函数图像', '立体几何', '概率统计'],
                        'L5': ['导数应用', '解析几何', '竞赛题目']
                    }
                },
                '物理': {
                    'topics': {
                        'L3': ['力学基础', '简单运动', '声光现象'],
                        'L4': ['牛顿定律', '电学基础', '光学原理'],
                        'L5': ['电磁学', '热学', '竞赛物理']
                    },
                    'resources': {
                        'L3': ['力学实验', '运动分析', '声光现象'],
                        'L4': ['牛顿定律应用', '电路分析', '光学实验'],
                        'L5': ['电磁感应', '热力学', '竞赛题目']
                    }
                },
                '化学': {
                    'topics': {
                        'L3': ['化学基础', '元素周期', '化学反应'],
                        'L4': ['有机化学', '无机化学', '化学计算'],
                        'L5': ['物理化学', '竞赛化学', '实验技巧']
                    },
                    'resources': {
                        'L3': ['元素认识', '化学反应', '化学计算'],
                        'L4': ['有机化合物', '无机化合物', '化学平衡'],
                        'L5': ['化学反应原理', '化学实验', '竞赛题目']
                    }
                }
            },
            'learning_styles': {
                '视觉学习': ['图表', '图像', '视频', '动画'],
                '听觉学习': ['音频', '讲解', '讨论', '音乐'],
                '实践学习': ['实验', '操作', '动手', '练习'],
                '混合学习': ['综合', '多样', '结合', '全面']
            },
            'difficulty_keywords': {
                'easy': ['简单', '基础', '入门', '容易'],
                'medium': ['中等', '适中', '一般', '普通'],
                'hard': ['困难', '复杂', '高级', '挑战'],
                'expert': ['专家', '竞赛', '顶尖', '精英']
            }
        }
    
    def initialize_response_templates(self):
        """初始化回复模板"""
        return {
            'greeting': [
                "你好！我是你的AI导师小智 👋",
                "很高兴见到你！我是你的学习助手 🤖",
                "欢迎来到AI自习室！我是小智，你的专属导师 ✨"
            ],
            'encouragement': [
                "很棒的问题！让我来帮助你 💪",
                "这是一个很好的学习点！ 👍",
                "你的学习态度很积极！继续加油 🌟"
            ],
            'clarification': [
                "请详细描述一下你的问题，这样我能更好地帮助你 🤔",
                "你能说得更具体一些吗？ 📝",
                "我需要更多信息来为你提供最合适的帮助 💡"
            ]
        }

class AITutorAPI:
    def __init__(self):
        self.tutor_system = AITutorSystem()
        self.geometry_generator = GeometryGenerator()
        self.competition_bank = CompetitionProblemBank()
        self.ollama_url = "http://localhost:11434/api/generate"
        self.use_llm = os.getenv('USE_LLM', 'true').lower() == 'true'
        self.fallback_to_rules = os.getenv('FALLBACK_TO_RULES', 'true').lower() == 'true'
        self.current_model = "qwen2.5:7b"  # 默认模型
        self.available_models = ["qwen2.5:7b", "deepseek-coder:6.7b"]
    
    def analyze_user_intent(self, message: str, user_context: Dict) -> Dict:
        """分析用户意图"""
        message_lower = message.lower()
        
        # 意图识别
        intent_patterns = {
            'math_help': ['数学', '计算', '算', '题', '公式', '方程'],
            'study_plan': ['计划', '安排', '学习', '复习', '时间'],
            'question_help': ['问题', '不懂', '解答', '不会', '困难'],
            'resource_request': ['资料', '推荐', '内容', '资源', '书'],
            'progress_check': ['进度', '成绩', '表现', '水平', '能力'],
            'greeting': ['你好', 'hi', 'hello', '开始', '初次'],
            'encouragement': ['加油', '努力', '坚持', '继续']
        }
        
        detected_intent = 'general'
        confidence = 0
        
        for intent, keywords in intent_patterns.items():
            matches = sum(1 for keyword in keywords if keyword in message_lower)
            if matches > 0:
                confidence = matches / len(keywords)
                detected_intent = intent
                break
        
        return {
            'intent': detected_intent,
            'confidence': confidence,
            'keywords': self.extract_keywords(message)
        }
    
    def extract_keywords(self, message: str) -> List[str]:
        """提取关键词"""
        # 简单的关键词提取
        keywords = []
        
        # 学科关键词
        subjects = ['数学', '语文', '英语', '物理', '化学', '生物', '科学']
        for subject in subjects:
            if subject in message:
                keywords.append(subject)
        
        # 难度关键词
        for difficulty, words in self.tutor_system.knowledge_base['difficulty_keywords'].items():
            for word in words:
                if word in message:
                    keywords.append(difficulty)
                    break
        
        # 学习类型关键词
        for style, words in self.tutor_system.knowledge_base['learning_styles'].items():
            for word in words:
                if word in message:
                    keywords.append(style)
                    break
        
        return keywords
    
    def needs_geometry_diagram(self, message: str) -> bool:
        """检查是否需要生成几何图形"""
        geometry_keywords = [
            '几何', '图形', '三角形', '四边形', '圆形', '正方形', '长方形', 
            '平行四边形', '梯形', '菱形', '角度', '边长', '面积', '周长',
            '勾股定理', '相似', '全等', '证明', '画图', '作图'
        ]
        return any(keyword in message for keyword in geometry_keywords)
    
    def generate_response(self, message: str, user_context: Dict) -> Dict:
        """生成AI回复"""
        # 分析用户意图
        intent_analysis = self.analyze_user_intent(message, user_context)
        
        # 尝试使用LLM生成回复
        if self.use_llm:
            try:
                llm_response = self.generate_llm_response(message, user_context, intent_analysis)
                if llm_response:
                    return llm_response
            except Exception as e:
                print(f"LLM生成失败，回退到规则回复: {e}")
        
        # 回退到规则回复
        if self.fallback_to_rules:
            return self.generate_rule_response(message, user_context, intent_analysis)
        else:
            return {
                'response': '抱歉，AI服务暂时不可用，请稍后再试。',
                'recommendations': [],
                'suggestions': [],
                'intent': intent_analysis['intent'],
                'keywords': intent_analysis['keywords']
            }
    
    def generate_llm_response(self, message: str, user_context: Dict, intent_analysis: Dict) -> Dict:
        """使用本地LLM生成回复"""
        user_level = user_context.get('level', 'L1')
        user_grade = user_context.get('grade', '小学三年级')
        user_subjects = user_context.get('subjects', ['数学', '语文'])
        
        # 构建系统提示词
        system_prompt = f"""你是一个专业的AI学习导师，名字叫小智。你专门教授{user_grade}学生各学科内容。

学生信息：
- 年级：{user_grade}
- 水平等级：{user_level}
- 兴趣学科：{', '.join(user_subjects)}

专业指导原则：
1. 用温暖、鼓励的语气与学生交流
2. 根据学生水平提供合适难度的内容
3. 数学题要提供详细解题步骤
4. 几何题用ASCII图形展示，格式：
   ```
   图形
   ```
5. 鼓励学生思考，培养学习兴趣
6. 提供实用的学习建议和方法

回复要求：
1. 用中文回复，语气亲切
2. 适当使用emoji增加趣味性
3. 提供具体的学习内容和练习
4. 鼓励学生继续学习
5. 根据学生问题提供个性化建议"""

        # 构建用户消息
        user_prompt = f"学生说：{message}\n\n请作为AI导师小智回复："
        
        # 检查是否需要生成图形
        if self.needs_geometry_diagram(message):
            user_prompt += "\n\n注意：如果涉及几何图形，请用ASCII艺术绘制简单的图形，格式如下：\n```\n图形描述\n```"
        
        # 调用Ollama API
        payload = {
            "model": self.current_model,
            "prompt": f"{system_prompt}\n\n{user_prompt}",
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "max_tokens": 500
            }
        }
        
        response = requests.post(
            self.ollama_url, 
            json=payload, 
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '').strip()
            
            # 生成推荐内容
            recommendations = self.generate_recommendations(
                intent_analysis['intent'],
                intent_analysis['keywords'],
                user_context
            )
            
            # 生成学习建议
            suggestions = self.generate_suggestions(
                intent_analysis['intent'],
                user_context
            )
            
            return {
                'response': ai_response,
                'recommendations': recommendations,
                'suggestions': suggestions,
                'intent': intent_analysis['intent'],
                'keywords': intent_analysis['keywords'],
                'source': 'llm'
            }
        
        return None
    
    def generate_rule_response(self, message: str, user_context: Dict, intent_analysis: Dict) -> Dict:
        """生成规则回复（兜底方案）"""
        # 获取用户信息
        user_level = user_context.get('level', 'L1')
        user_grade = user_context.get('grade', '小学三年级')
        user_subjects = user_context.get('subjects', ['数学', '语文'])
        
        # 根据意图生成回复
        response = self.generate_intent_response(
            intent_analysis['intent'], 
            message, 
            user_context,
            intent_analysis['keywords']
        )
        
        # 生成推荐内容
        recommendations = self.generate_recommendations(
            intent_analysis['intent'],
            intent_analysis['keywords'],
            user_context
        )
        
        # 生成学习建议
        suggestions = self.generate_suggestions(
            intent_analysis['intent'],
            user_context
        )
        
        return {
            'response': response,
            'recommendations': recommendations,
            'suggestions': suggestions,
            'intent': intent_analysis['intent'],
            'keywords': intent_analysis['keywords'],
            'source': 'rules'
        }
    
    def generate_intent_response(self, intent: str, message: str, user_context: Dict, keywords: List[str]) -> str:
        """根据意图生成回复"""
        user_level = user_context.get('level', 'L1')
        user_grade = user_context.get('grade', '小学三年级')
        
        if intent == 'math_help':
            return self.generate_math_response(user_level, user_grade, keywords)
        elif intent == 'study_plan':
            return self.generate_study_plan_response(user_level, user_grade)
        elif intent == 'question_help':
            return self.generate_question_response(user_level, user_grade)
        elif intent == 'resource_request':
            return self.generate_resource_response(user_level, user_grade, keywords)
        elif intent == 'progress_check':
            return self.generate_progress_response(user_level, user_grade)
        elif intent == 'greeting':
            return random.choice(self.tutor_system.response_templates['greeting'])
        else:
            return self.generate_general_response(user_level, user_grade)
    
    def generate_math_response(self, level: str, grade: str, keywords: List[str]) -> str:
        """生成数学相关回复"""
        math_topics = self.tutor_system.knowledge_base['subjects']['数学']['topics'].get(level, [])
        math_resources = self.tutor_system.knowledge_base['subjects']['数学']['resources'].get(level, [])
        
        response = f"好的！我来帮你解决数学问题 📐\n\n"
        response += f"根据你当前的{grade}水平，我推荐这些数学内容：\n"
        
        for topic in math_topics:
            response += f"• {topic}\n"
        
        response += f"\n相关学习资源：\n"
        for resource in math_resources:
            response += f"• {resource}\n"
        
        response += f"\n你想练习哪个方面呢？我可以为你推荐具体的题目和讲解。"
        
        return response
    
    def generate_study_plan_response(self, level: str, grade: str) -> str:
        """生成学习计划回复"""
        weekly_goals = {'L1': 15, 'L2': 20, 'L3': 25, 'L4': 30, 'L5': 40}
        goal = weekly_goals.get(level, 20)
        
        response = f"让我为你制定一个个性化的学习计划 📅\n\n"
        response += f"基于你的{grade}水平，我建议：\n"
        response += f"• 每周完成{goal}道题目\n"
        response += f"• 每天学习1-2小时\n"
        response += f"• 重点学科：数学、语文\n"
        response += f"• 定期复习薄弱知识点\n\n"
        response += f"你希望我为你生成详细的学习计划吗？"
        
        return response
    
    def generate_question_response(self, level: str, grade: str) -> str:
        """生成问题解答回复"""
        response = f"我很乐意帮你解答问题！❓\n\n"
        response += f"请详细描述你的问题，比如：\n"
        response += f"• 具体是哪个学科的问题？\n"
        response += f"• 遇到了什么困难？\n"
        response += f"• 需要什么类型的帮助？\n\n"
        response += f"我会根据你的{grade}水平，用最适合的方式为你解答。"
        
        return response
    
    def generate_resource_response(self, level: str, grade: str, keywords: List[str]) -> str:
        """生成资源推荐回复"""
        response = f"我来为你推荐一些优质的学习资料 📚\n\n"
        response += f"根据你的{grade}水平和兴趣，我为你精选了：\n"
        
        # 根据关键词推荐资源
        if '数学' in keywords:
            response += f"• 数学相关资源\n"
        if '语文' in keywords:
            response += f"• 语文相关资源\n"
        if '英语' in keywords:
            response += f"• 英语相关资源\n"
        
        response += f"\n这些资料都是经过筛选的，适合你的学习水平。"
        
        return response
    
    def generate_progress_response(self, level: str, grade: str) -> str:
        """生成进度查询回复"""
        response = f"让我来分析一下你的学习进度 📊\n\n"
        response += f"根据你的学习记录：\n"
        response += f"• 已完成题目：156道\n"
        response += f"• 平均正确率：85%\n"
        response += f"• 连续学习：7天\n"
        response += f"• 当前水平：{level}\n\n"
        response += f"你的表现很不错！继续保持这个学习节奏。"
        
        return response
    
    def generate_general_response(self, level: str, grade: str) -> str:
        """生成通用回复"""
        response = f"我理解你的问题 😊\n\n"
        response += f"作为你的AI导师，我可以帮助你：\n"
        response += f"• 解答学习问题\n"
        response += f"• 推荐学习内容\n"
        response += f"• 制定学习计划\n"
        response += f"• 分析学习进度\n"
        response += f"• 提供学习建议\n\n"
        response += f"请告诉我你具体需要什么帮助，我会为你提供最合适的建议！"
        
        return response
    
    def generate_recommendations(self, intent: str, keywords: List[str], user_context: Dict) -> List[Dict]:
        """生成推荐内容"""
        user_level = user_context.get('level', 'L1')
        recommendations = []
        
        if intent == 'math_help':
            recommendations = [
                {
                    'type': 'question',
                    'title': '数学基础练习',
                    'subject': '数学',
                    'difficulty': user_level,
                    'description': '适合当前水平的数学题目'
                },
                {
                    'type': 'video',
                    'title': '数学概念讲解',
                    'subject': '数学',
                    'difficulty': user_level,
                    'description': '生动有趣的数学视频'
                },
                {
                    'type': 'test',
                    'title': '数学能力测试',
                    'subject': '数学',
                    'difficulty': user_level,
                    'description': '评估数学掌握程度'
                }
            ]
        elif intent == 'study_plan':
            recommendations = [
                {
                    'type': 'plan',
                    'title': '个性化学习计划',
                    'subject': '综合',
                    'difficulty': user_level,
                    'description': '根据你的水平定制的学习计划'
                },
                {
                    'type': 'schedule',
                    'title': '每日学习时间表',
                    'subject': '综合',
                    'difficulty': user_level,
                    'description': '合理分配学习时间'
                }
            ]
        else:
            recommendations = [
                {
                    'type': 'guide',
                    'title': '使用指南',
                    'subject': '综合',
                    'difficulty': user_level,
                    'description': '了解AI导师的各项功能'
                }
            ]
        
        return recommendations
    
    def generate_suggestions(self, intent: str, user_context: Dict) -> List[Dict]:
        """生成学习建议"""
        suggestions = []
        
        if intent == 'math_help':
            suggestions = [
                {'type': 'exercise', 'title': '开始数学练习', 'action': 'startMathPractice'},
                {'type': 'video', 'title': '观看数学视频', 'action': 'watchMathVideo'},
                {'type': 'test', 'title': '数学水平测试', 'action': 'takeMathTest'}
            ]
        elif intent == 'study_plan':
            suggestions = [
                {'type': 'plan', 'title': '生成学习计划', 'action': 'generateStudyPlan'},
                {'type': 'schedule', 'title': '制定时间表', 'action': 'createSchedule'}
            ]
        else:
            suggestions = [
                {'type': 'chat', 'title': '继续对话', 'action': 'continueChat'},
                {'type': 'help', 'title': '获取帮助', 'action': 'getHelp'}
            ]
        
        return suggestions

# 创建API实例
ai_tutor_api = AITutorAPI()

# API路由
@app.route('/api/ai-tutor/chat', methods=['POST'])
def chat_with_tutor():
    """与AI导师对话"""
    try:
        data = request.json
        message = data.get('message', '')
        user_context = data.get('user_context', {})
        
        if not message:
            return jsonify({
                'success': False,
                'message': '消息不能为空'
            }), 400
        
        # 生成AI回复
        response = ai_tutor_api.generate_response(message, user_context)
        
        # 保存对话历史
        conversation_id = data.get('conversation_id')
        if conversation_id:
            ai_tutor_api.tutor_system.conversation_memory[conversation_id] = ai_tutor_api.tutor_system.conversation_memory.get(conversation_id, [])
            ai_tutor_api.tutor_system.conversation_memory[conversation_id].append({
                'timestamp': datetime.now().isoformat(),
                'user_message': message,
                'ai_response': response['response'],
                'intent': response['intent'],
                'keywords': response['keywords']
            })
        
        return jsonify({
            'success': True,
            'response': response['response'],
            'recommendations': response['recommendations'],
            'suggestions': response['suggestions'],
            'intent': response['intent'],
            'keywords': response['keywords']
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'处理请求时出错: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/recommendations', methods=['POST'])
def get_recommendations():
    """获取学习内容推荐"""
    try:
        data = request.json
        user_context = data.get('user_context', {})
        keywords = data.get('keywords', [])
        
        user_level = user_context.get('level', 'L1')
        user_grade = user_context.get('grade', '小学三年级')
        
        recommendations = ai_tutor_api.generate_recommendations('general', keywords, user_context)
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取推荐时出错: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/conversation/<conversation_id>', methods=['GET'])
def get_conversation_history(conversation_id):
    """获取对话历史"""
    try:
        history = ai_tutor_api.tutor_system.conversation_memory.get(conversation_id, [])
        
        return jsonify({
            'success': True,
            'conversation_history': history
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取对话历史时出错: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/analyze', methods=['POST'])
def analyze_message():
    """分析消息意图"""
    try:
        data = request.json
        message = data.get('message', '')
        user_context = data.get('user_context', {})
        
        intent_analysis = ai_tutor_api.analyze_user_intent(message, user_context)
        
        return jsonify({
            'success': True,
            'intent': intent_analysis['intent'],
            'confidence': intent_analysis['confidence'],
            'keywords': intent_analysis['keywords']
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'分析消息时出错: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/config', methods=['GET'])
def get_config():
    """获取AI导师配置"""
    return jsonify({
        'success': True,
        'use_llm': ai_tutor_api.use_llm,
        'fallback_to_rules': ai_tutor_api.fallback_to_rules,
        'ollama_url': ai_tutor_api.ollama_url
    })

@app.route('/api/ai-tutor/config', methods=['POST'])
def update_config():
    """更新AI导师配置"""
    try:
        data = request.json
        use_llm = data.get('use_llm')
        fallback_to_rules = data.get('fallback_to_rules')
        
        if use_llm is not None:
            ai_tutor_api.use_llm = use_llm
        if fallback_to_rules is not None:
            ai_tutor_api.fallback_to_rules = fallback_to_rules
        
        return jsonify({
            'success': True,
            'message': '配置更新成功',
            'use_llm': ai_tutor_api.use_llm,
            'fallback_to_rules': ai_tutor_api.fallback_to_rules
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'更新配置时出错: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/test-llm', methods=['POST'])
def test_llm():
    """测试LLM连接"""
    try:
        test_message = "你好，请用中文打个招呼"
        payload = {
            "model": ai_tutor_api.current_model,
            "prompt": test_message,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "max_tokens": 100
            }
        }
        
        response = requests.post(
            ai_tutor_api.ollama_url, 
            json=payload, 
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('response', '').strip()
            return jsonify({
                'success': True,
                'message': 'LLM连接正常',
                'response': ai_response
            })
        else:
            return jsonify({
                'success': False,
                'message': f'LLM连接失败，状态码: {response.status_code}'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'LLM连接测试失败: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/geometry-problem', methods=['POST'])
def generate_geometry_problem():
    """生成几何题目"""
    try:
        data = request.json
        user_level = data.get('user_level', 'L1')
        topic = data.get('topic', None)
        
        problem = ai_tutor_api.geometry_generator.generate_geometry_problem(user_level, topic)
        
        return jsonify({
            'success': True,
            'problem': problem
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'生成几何题目失败: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/geometry-help', methods=['GET'])
def get_geometry_help():
    """获取几何学习帮助"""
    try:
        help_text = ai_tutor_api.geometry_generator.get_geometry_help()
        
        return jsonify({
            'success': True,
            'help': help_text
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取几何帮助失败: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/competition-problem', methods=['POST'])
def get_competition_problem():
    """获取竞赛题目"""
    try:
        data = request.json
        grade = data.get('grade', '初二')
        difficulty = data.get('difficulty', 'medium')
        competition = data.get('competition', 'huaruogeng')
        
        problem = ai_tutor_api.competition_bank.get_problem_by_grade(grade, difficulty)
        
        if not problem:
            # 如果没有找到，尝试从华罗庚杯获取
            problem = ai_tutor_api.competition_bank.get_problem_by_level('level_1', 'huaruogeng')
        
        if problem:
            return jsonify({
                'success': True,
                'problem': problem
            })
        else:
            return jsonify({
                'success': False,
                'message': '暂无适合的竞赛题目'
            })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取竞赛题目失败: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/models', methods=['GET'])
def get_available_models():
    """获取可用模型列表"""
    try:
        return jsonify({
            'success': True,
            'models': ai_tutor_api.available_models,
            'current_model': ai_tutor_api.current_model
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'获取模型列表失败: {str(e)}'
        }), 500

@app.route('/api/ai-tutor/models', methods=['POST'])
def switch_model():
    """切换模型"""
    try:
        data = request.json
        new_model = data.get('model')
        
        if new_model not in ai_tutor_api.available_models:
            return jsonify({
                'success': False,
                'message': f'模型 {new_model} 不可用'
            }), 400
        
        ai_tutor_api.current_model = new_model
        
        return jsonify({
            'success': True,
            'message': f'已切换到模型: {new_model}',
            'current_model': ai_tutor_api.current_model
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'切换模型失败: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)

