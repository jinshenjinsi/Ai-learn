#!/usr/bin/env python3
"""
测试改进后的AI导师功能
验证回答准确性和几何题目生成
"""

import requests
import json
import time

# 配置
BASE_URL = "http://localhost:5001"
USER_CONTEXT = {
    "level": "L3",
    "grade": "初中二年级", 
    "subjects": ["数学", "物理", "化学"]
}

def test_ai_tutor():
    """测试AI导师功能"""
    print("🤖 测试改进后的AI导师系统")
    print("=" * 50)
    
    # 测试1: 基础对话
    print("\n📝 测试1: 基础对话")
    test_message("你好，我是初中二年级学生")
    
    # 测试2: 具体问题
    print("\n📝 测试2: 具体数学问题")
    test_message("我想学习勾股定理，能给我详细解释一下吗？")
    
    # 测试3: 几何题目请求
    print("\n📝 测试3: 几何题目请求")
    test_message("请给我出几道八年级的几何题")
    
    # 测试4: 几何题目生成API
    print("\n📝 测试4: 几何题目生成API")
    test_geometry_api()
    
    # 测试5: 学习计划请求
    print("\n📝 测试5: 学习计划请求")
    test_message("帮我制定一个数学学习计划")

def test_message(message):
    """测试AI导师对话"""
    try:
        response = requests.post(
            f"{BASE_URL}/api/ai-tutor/chat",
            json={
                "message": message,
                "user_context": USER_CONTEXT
            },
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"👤 用户: {message}")
                print(f"🤖 AI: {data['response']}")
                print(f"📊 来源: {data.get('source', '未知')}")
            else:
                print(f"❌ 错误: {data.get('message', '未知错误')}")
        else:
            print(f"❌ HTTP错误: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求失败: {str(e)}")

def test_geometry_api():
    """测试几何题目生成API"""
    try:
        response = requests.post(
            f"{BASE_URL}/api/ai-tutor/geometry-problem",
            json={
                "user_level": "L3",
                "topic": None
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                problem = data['problem']
                print(f"🔺 题目: {problem['title']}")
                print(f"❓ 问题: {problem['question']}")
                print(f"📐 图形:")
                print(problem['diagram'])
                print(f"💡 解析: {problem['solution']}")
                print(f"⭐ 难度: {problem['difficulty']}")
            else:
                print(f"❌ 错误: {data.get('message', '未知错误')}")
        else:
            print(f"❌ HTTP错误: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求失败: {str(e)}")

def test_llm_connection():
    """测试LLM连接"""
    print("\n🔗 测试LLM连接")
    try:
        response = requests.post(
            f"{BASE_URL}/api/ai-tutor/test-llm",
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✅ LLM连接正常: {data['response']}")
            else:
                print(f"❌ LLM连接失败: {data.get('message', '未知错误')}")
        else:
            print(f"❌ HTTP错误: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求失败: {str(e)}")

if __name__ == "__main__":
    print("🚀 开始测试改进后的AI导师系统...")
    
    # 测试LLM连接
    test_llm_connection()
    
    # 测试AI导师功能
    test_ai_tutor()
    
    print("\n✅ 测试完成！")
    print("\n💡 改进说明:")
    print("1. 优化了提示词，提高回答准确性")
    print("2. 添加了几何题目生成功能")
    print("3. 集成了ASCII图形显示")
    print("4. 改进了上下文理解")
    print("5. 提供了具体的解题步骤")
