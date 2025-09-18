#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI自习室服务启动脚本
启动所有后端服务
"""

import subprocess
import time
import sys
import os
from threading import Thread

def start_service(script_name, port, description):
    """启动单个服务"""
    try:
        print(f"🚀 启动 {description} (端口 {port})...")
        process = subprocess.Popen([
            sys.executable, script_name
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        
        # 等待服务启动
        time.sleep(2)
        
        if process.poll() is None:
            print(f"✅ {description} 启动成功 (PID: {process.pid})")
            return process
        else:
            print(f"❌ {description} 启动失败")
            return None
    except Exception as e:
        print(f"❌ 启动 {description} 时出错: {e}")
        return None

def main():
    """主函数"""
    print("🎓 AI自习室服务启动器")
    print("=" * 50)
    
    # 服务配置
    services = [
        {
            'script': 'backend/ai_tutor_api.py',
            'port': 5001,
            'description': 'AI导师服务'
        },
        {
            'script': 'backend/user_api.py',
            'port': 5002,
            'description': '用户管理服务'
        },
        {
            'script': 'backend/learning_api.py',
            'port': 5003,
            'description': '学习内容服务'
        },
        {
            'script': 'backend/digital_assistant_api.py',
            'port': 5004,
            'description': '数字人助手服务'
        },
        {
            'script': 'backend/smart_question_api.py',
            'port': 5005,
            'description': '智能出题服务'
        }
    ]
    
    processes = []
    
    # 启动所有服务
    for service in services:
        process = start_service(service['script'], service['port'], service['description'])
        if process:
            processes.append(process)
    
    if not processes:
        print("❌ 没有服务成功启动")
        return
    
    print("\n🎉 所有服务启动完成！")
    print("=" * 50)
    print("📱 前端页面:")
    print("   • 欢迎页面: http://localhost:8000/prototype/welcome.html")
    print("   • 登录页面: http://localhost:8000/prototype/login.html")
    print("   • 学习中心: http://localhost:8000/prototype/dashboard.html")
    print("   • AI导师: http://localhost:8000/prototype/ai-tutor.html")
    print("\n🔧 后端API:")
    print("   • AI导师API: http://localhost:5001")
    print("   • 用户管理API: http://localhost:5002")
    print("   • 学习内容API: http://localhost:5003")
    print("   • 数字人助手API: http://localhost:5004")
    print("\n按 Ctrl+C 停止所有服务")
    
    try:
        # 等待所有进程
        for process in processes:
            process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 正在停止所有服务...")
        for process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except:
                process.kill()
        print("✅ 所有服务已停止")

if __name__ == '__main__':
    main()
