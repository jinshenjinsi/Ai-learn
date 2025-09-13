#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试数据库连接和查询
"""

import sqlite3
import os

def test_database():
    db_path = 'users.db'
    
    print(f"数据库文件路径: {db_path}")
    print(f"文件是否存在: {os.path.exists(db_path)}")
    
    if os.path.exists(db_path):
        print(f"文件大小: {os.path.getsize(db_path)} 字节")
        print(f"文件权限: {oct(os.stat(db_path).st_mode)}")
    
    try:
        # 尝试连接数据库
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 检查表是否存在
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print(f"数据库中的表: {tables}")
        
        # 检查用户表结构
        cursor.execute("PRAGMA table_info(users);")
        columns = cursor.fetchall()
        print(f"用户表结构: {columns}")
        
        # 查询用户数据
        cursor.execute("SELECT id, username, email FROM users;")
        users = cursor.fetchall()
        print(f"用户数据: {users}")
        
        conn.close()
        print("数据库连接测试成功！")
        
    except Exception as e:
        print(f"数据库连接失败: {e}")

if __name__ == "__main__":
    test_database()

