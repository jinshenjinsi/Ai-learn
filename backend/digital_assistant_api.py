#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数字人助手API
提供智能助手服务，支持语音交互、意图识别和系统模块调用
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import re
from datetime import datetime

app = Flask(__name__)
CORS(app)

class DigitalAssistant:
    def __init__(self):
        self.name = "小智"
        self.personality = "活泼、友好、专业"
        self.capabilities = [
            "课程推荐", "题目解答", "学习进度查询", 
            "系统导航", "学习建议", "竞赛辅导"
        ]
    
    def analyze_intent(self, user_query):
        """分析用户意图"""
        query = user_query.lower()
        
        # 学习相关意图
        if any(word in query for word in ["学习", "课程", "章节", "上课"]):
            return "learning", self.get_learning_response(user_query)
        
        # 题目相关意图
        elif any(word in query for word in ["题目", "做题", "练习", "考试", "竞赛"]):
            return "questions", self.get_questions_response(user_query)
        
        # 进度查询意图
        elif any(word in query for word in ["进度", "完成", "统计", "成绩"]):
            return "progress", self.get_progress_response(user_query)
        
        # 系统导航意图
        elif any(word in query for word in ["打开", "进入", "跳转", "导航"]):
            return "navigation", self.get_navigation_response(user_query)
        
        # 问候意图
        elif any(word in query for word in ["你好", "hi", "hello", "开始", "帮助"]):
            return "greeting", self.get_greeting_response(user_query)
        
        # 默认意图
        else:
            return "general", self.get_general_response(user_query)
    
    def get_greeting_response(self, query):
        """问候响应"""
        responses = [
            f"你好！我是{self.name}，你的AI学习助手！👋 我可以帮你学习、做题、查看进度哦！",
            f"欢迎来到AI自习室！我是{self.name}，有什么可以帮助你的吗？✨",
            f"嗨！我是{self.name}，你的专属学习伙伴！今天想学什么呢？📚",
            f"你好呀！{self.name}在这里！准备好开始学习之旅了吗？🚀"
        ]
        return {
            "reply": responses[datetime.now().second % len(responses)],
            "action": None,
            "emotion": "happy"
        }
    
    def get_learning_response(self, query):
        """学习相关响应"""
        # 检查具体学科
        subjects = {
            "数学": "数学", "语文": "语文", "英语": "英语", 
            "物理": "物理", "化学": "化学", "生物": "生物"
        }
        
        detected_subject = None
        for keyword, subject in subjects.items():
            if keyword in query:
                detected_subject = subject
                break
        
        if detected_subject:
            return {
                "reply": f"好的！我来为你打开{detected_subject}课程！📖 让我们开始学习吧！",
                "action": "open_learning",
                "subject": detected_subject,
                "emotion": "excited"
            }
        else:
            return {
                "reply": "你想要学习什么科目呢？我可以为你推荐数学、语文、英语、物理、化学等课程！📚",
                "action": "show_subjects",
                "emotion": "helpful"
            }
    
    def get_questions_response(self, query):
        """题目相关响应"""
        # 检查难度
        difficulty_keywords = {
            "简单": "easy", "基础": "easy", "入门": "easy",
            "中等": "medium", "一般": "medium", "普通": "medium", 
            "困难": "hard", "难": "hard", "竞赛": "hard", "压轴": "hard"
        }
        
        detected_difficulty = "medium"  # 默认中等
        for keyword, difficulty in difficulty_keywords.items():
            if keyword in query:
                detected_difficulty = difficulty
                break
        
        # 检查题目数量
        numbers = re.findall(r'\d+', query)
        question_count = int(numbers[0]) if numbers else 5
        
        return {
            "reply": f"好的！我来为你准备{question_count}道{detected_difficulty}难度的题目！准备好接受挑战了吗？💪",
            "action": "generate_questions",
            "difficulty": detected_difficulty,
            "count": min(question_count, 10),  # 最多10题
            "emotion": "confident"
        }
    
    def get_progress_response(self, query):
        """进度查询响应"""
        return {
            "reply": "让我为你查看最新的学习进度！📊 看看你的学习成果如何！",
            "action": "show_progress",
            "emotion": "encouraging"
        }
    
    def get_navigation_response(self, query):
        """导航响应"""
        navigation_map = {
            "学习计划": ("学习计划", "open_learning_plan"),
            "课程": ("课程页面", "open_courses"),
            "题库": ("题库", "open_questions"),
            "进度": ("学习进度", "open_progress"),
            "竞赛": ("竞赛题目", "open_competition"),
            "老师": ("AI导师", "open_ai_tutor"),
            "首页": ("欢迎页面", "open_welcome"),
            "注册": ("注册页面", "open_register"),
            "登录": ("登录页面", "open_login")
        }
        
        for keyword, (display_name, action) in navigation_map.items():
            if keyword in query:
                return {
                    "reply": f"好的！正在为你打开{display_name}！🎯",
                    "action": action,
                    "emotion": "helpful"
                }
        
        return {
            "reply": "你想要去哪里呢？我可以帮你导航到学习计划、题库、进度页面等！🗺️",
            "action": "show_navigation_options",
            "emotion": "helpful"
        }
    
    def get_general_response(self, query):
        """通用响应"""
        responses = [
            f"我是{self.name}，你的AI学习助手！我可以帮你学习、做题、查看进度。有什么具体需要帮助的吗？🤔",
            "听起来很有趣！让我想想怎么帮你... 你可以试试说'学习数学'、'出几道题'或者'查看进度'！💡",
            "嗯... 我不太确定你的意思，但我会努力理解！你可以说更具体一点，比如想学什么科目？🎯",
            f"作为{self.name}，我最擅长学习辅导！试试问我关于课程、题目或者学习进度的问题吧！📚"
        ]
        return {
            "reply": responses[datetime.now().second % len(responses)],
            "action": "show_help",
            "emotion": "curious"
        }

# 创建数字人助手实例
assistant = DigitalAssistant()

@app.route('/api/assistant', methods=['POST'])
def handle_assistant_request():
    """处理助手请求"""
    try:
        data = request.get_json()
        user_query = data.get('query', '').strip()
        
        if not user_query:
            return jsonify({
                'success': False,
                'message': '请输入你的问题或指令'
            }), 400
        
        # 分析用户意图
        intent, response = assistant.analyze_intent(user_query)
        
        # 添加时间戳和会话ID
        response.update({
            'timestamp': datetime.now().isoformat(),
            'intent': intent,
            'assistant_name': assistant.name
        })
        
        return jsonify({
            'success': True,
            'reply': response['reply'],
            'action': response['action'],
            'emotion': response.get('emotion', 'neutral'),
            'intent': intent,
            'data': {k: v for k, v in response.items() 
                    if k not in ['reply', 'action', 'emotion']}
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'助手处理失败: {str(e)}'
        }), 500

@app.route('/api/assistant/capabilities', methods=['GET'])
def get_capabilities():
    """获取助手能力"""
    return jsonify({
        'success': True,
        'assistant': {
            'name': assistant.name,
            'personality': assistant.personality,
            'capabilities': assistant.capabilities
        }
    })

@app.route('/api/assistant/status', methods=['GET'])
def get_status():
    """获取助手状态"""
    return jsonify({
        'success': True,
        'status': 'online',
        'timestamp': datetime.now().isoformat(),
        'assistant': assistant.name
    })

if __name__ == '__main__':
    print("🤖 数字人助手API启动中...")
    print(f"📡 服务地址: http://localhost:5004")
    print(f"🎯 助手名称: {assistant.name}")
    print(f"✨ 性格特点: {assistant.personality}")
    app.run(host='0.0.0.0', port=5004, debug=True)

