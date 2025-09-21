#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
优化版服务启动脚本
减少重启，提高稳定性
"""

import subprocess
import time
import signal
import sys
import os

def start_service(name, command, port):
    """启动单个服务"""
    print(f"🚀 启动 {name} 服务...")
    try:
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            preexec_fn=os.setsid
        )
        print(f"✅ {name} 服务已启动 (PID: {process.pid})")
        return process
    except Exception as e:
        print(f"❌ 启动 {name} 服务失败: {e}")
        return None

def main():
    """主函数"""
    print("🔧 启动优化版AI学习系统服务...")
    
    # 切换到项目目录
    os.chdir("/Users/jinshenjinsi/Desktop/jinqi/AI学习")
    
    # 启动服务
    services = [
        ("用户API", "python -c \"from backend.user_api import app; app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)\"", 5000),
        ("AI导师API", "python -c \"from backend.ai_tutor_api import app; app.run(host='0.0.0.0', port=5001, debug=False, use_reloader=False)\"", 5001),
        ("学习API", "python -c \"from backend.learning_api import app; app.run(host='0.0.0.0', port=5003, debug=False, use_reloader=False)\"", 5003),
        ("前端服务", "python -m http.server 8080 --directory prototype", 8080)
    ]
    
    processes = []
    
    for name, command, port in services:
        process = start_service(name, command, port)
        if process:
            processes.append((name, process, port))
        time.sleep(2)  # 等待服务启动
    
    print("\n🎉 所有服务启动完成！")
    print("📋 服务状态:")
    for name, process, port in processes:
        print(f"  - {name}: http://localhost:{port}")
    
    print("\n按 Ctrl+C 停止所有服务...")
    
    try:
        # 等待用户中断
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 正在停止所有服务...")
        for name, process, port in processes:
            try:
                os.killpg(os.getpgid(process.pid), signal.SIGTERM)
                print(f"✅ {name} 服务已停止")
            except:
                pass
        print("🎯 所有服务已停止")

if __name__ == "__main__":
    main()
