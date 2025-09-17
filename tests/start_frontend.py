#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI自习室前端服务器
提供静态文件服务
"""

import http.server
import socketserver
import os
import sys

def start_frontend_server(port=8000):
    """启动前端服务器"""
    # 切换到项目根目录
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # 创建自定义处理器
    class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
        def end_headers(self):
            # 添加CORS头
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            super().end_headers()
        
        def do_OPTIONS(self):
            # 处理预检请求
            self.send_response(200)
            self.end_headers()
    
    try:
        with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
            print(f"🌐 前端服务器启动成功！")
            print(f"📱 访问地址: http://localhost:{port}")
            print(f"📁 服务目录: {os.getcwd()}")
            print("\n🎯 主要页面:")
            print(f"   • 欢迎页面: http://localhost:{port}/prototype/welcome.html")
            print(f"   • 登录页面: http://localhost:{port}/prototype/login.html")
            print(f"   • 学习中心: http://localhost:{port}/prototype/dashboard.html")
            print(f"   • AI导师: http://localhost:{port}/prototype/ai-tutor.html")
            print(f"   • 数字人助手: http://localhost:{port}/prototype/digital-assistant.html")
            print("\n按 Ctrl+C 停止服务器")
            
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ 端口 {port} 已被占用，请尝试其他端口")
            print(f"💡 可以运行: python start_frontend.py {port + 1}")
        else:
            print(f"❌ 启动服务器失败: {e}")
    except KeyboardInterrupt:
        print("\n\n🛑 服务器已停止")

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    start_frontend_server(port)
