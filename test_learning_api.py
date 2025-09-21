#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试学习API
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.enhanced_learning_content import enhanced_learning_content

app = Flask(__name__)
CORS(app)

@app.route('/api/test/plan/<level>', methods=['GET'])
def test_plan(level):
    """测试学习计划"""
    try:
        subject = request.args.get('subject')
        print(f"🔍 API测试: level={level}, subject={subject}")
        print(f"🔍 数据库路径: {enhanced_learning_content.db_path}")
        print(f"🔍 数据库文件存在: {os.path.exists(enhanced_learning_content.db_path)}")
        
        # 直接测试数据库查询
        import sqlite3
        conn = sqlite3.connect(enhanced_learning_content.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT COUNT(*) as count FROM courses 
            WHERE grade_level = ? AND subject = ? AND is_active = 1
        ''', (level, subject))
        result = cursor.fetchone()
        print(f"🔍 数据库查询结果: {result['count']} 门课程")
        conn.close()
        
        plan = enhanced_learning_content.get_learning_plan(level, subject)
        print(f"🔍 API返回计划: {plan}")
        
        return jsonify({'success': True, 'plan': plan})
    except Exception as e:
        print(f"❌ API测试失败: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5004)
