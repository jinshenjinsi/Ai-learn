#!/usr/bin/env python3
"""
AI导师系统测试脚本
测试本地LLM集成功能
"""

import requests
import json
import time

def test_ai_tutor():
    """测试AI导师功能"""
    base_url = "http://localhost:5001/api/ai-tutor"
    
    # 测试用户数据
    user_context = {
        "user_id": "test_user",
        "level": "L1",
        "grade": "小学三年级",
        "subjects": ["数学", "语文"],
        "name": "测试学生"
    }
    
    print("🤖 AI导师系统测试")
    print("=" * 50)
    
    # 1. 测试配置获取
    print("\n1. 获取AI配置...")
    try:
        response = requests.get(f"{base_url}/config")
        config = response.json()
        print(f"✅ 配置获取成功: {config}")
    except Exception as e:
        print(f"❌ 配置获取失败: {e}")
        return
    
    # 2. 测试LLM连接
    print("\n2. 测试LLM连接...")
    try:
        response = requests.post(f"{base_url}/test-llm")
        result = response.json()
        if result['success']:
            print(f"✅ LLM连接正常: {result['response']}")
        else:
            print(f"❌ LLM连接失败: {result['message']}")
            return
    except Exception as e:
        print(f"❌ LLM连接测试失败: {e}")
        return
    
    # 3. 测试对话功能
    print("\n3. 测试对话功能...")
    test_messages = [
        "你好，我是小学三年级的学生",
        "我想学习数学",
        "帮我制定一个学习计划",
        "我不会做这道数学题：2+3=？"
    ]
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n--- 测试消息 {i} ---")
        print(f"用户: {message}")
        
        try:
            response = requests.post(f"{base_url}/chat", json={
                "message": message,
                "user_context": user_context,
                "conversation_id": f"test_conv_{i}"
            })
            
            result = response.json()
            if result['success']:
                print(f"AI回复: {result['response']}")
                print(f"回复来源: {result.get('source', 'unknown')}")
                print(f"意图: {result.get('intent', 'unknown')}")
                if result.get('recommendations'):
                    print(f"推荐内容: {len(result['recommendations'])} 项")
            else:
                print(f"❌ 对话失败: {result['message']}")
                
        except Exception as e:
            print(f"❌ 对话请求失败: {e}")
        
        time.sleep(1)  # 避免请求过快
    
    print("\n" + "=" * 50)
    print("🎉 测试完成！")

if __name__ == "__main__":
    test_ai_tutor()
