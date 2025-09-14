#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI自习室数据导入执行脚本
执行完整的数据获取与导入流程
"""

import os
import sys
import json
from datetime import datetime

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from init_enhanced_db import EnhancedDatabase
from data_import_tools import DataImportTools
from ai_solution_generator import AISolutionGenerator

def main():
    """主函数 - 执行完整的数据导入流程"""
    print("🚀 AI自习室数据获取与导入流程开始")
    print("=" * 60)
    
    # 第一步：初始化增强数据库
    print("\n📊 第一步：初始化增强数据库")
    print("-" * 40)
    
    try:
        db = EnhancedDatabase('enhanced_ai_study.db')
        print("✅ 数据库初始化完成")
        
        # 插入示例数据
        db.insert_sample_courses()
        db.insert_sample_questions()
        db.insert_sample_solutions()
        print("✅ 示例数据插入完成")
        
    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        return False
    
    # 第二步：创建数据导入工具
    print("\n🔧 第二步：创建数据导入工具")
    print("-" * 40)
    
    try:
        import_tool = DataImportTools('enhanced_ai_study.db')
        print("✅ 数据导入工具创建成功")
        
        # 显示当前统计
        stats = import_tool.get_import_statistics()
        print(f"📊 当前数据库统计:")
        for key, value in stats.items():
            if isinstance(value, dict):
                print(f"   {key}:")
                for sub_key, sub_value in value.items():
                    print(f"     {sub_key}: {sub_value}")
            else:
                print(f"   {key}: {value}")
                
    except Exception as e:
        print(f"❌ 数据导入工具创建失败: {e}")
        return False
    
    # 第三步：导入示例课程数据
    print("\n📚 第三步：导入示例课程数据")
    print("-" * 40)
    
    try:
        courses_file = '../data_samples/courses_sample.json'
        if os.path.exists(courses_file):
            with open(courses_file, 'r', encoding='utf-8') as f:
                courses_data = json.load(f)
            
            # 插入课程数据
            for course in courses_data['courses']:
                if import_tool._insert_course(course):
                    print(f"   ✅ 导入课程: {course['title']}")
                else:
                    print(f"   ❌ 导入失败: {course['title']}")
            
            import_tool.conn.commit()
            print("✅ 课程数据导入完成")
        else:
            print("⚠️  课程示例文件不存在，跳过课程导入")
            
    except Exception as e:
        print(f"❌ 课程数据导入失败: {e}")
    
    # 第四步：导入示例题目数据
    print("\n📝 第四步：导入示例题目数据")
    print("-" * 40)
    
    try:
        questions_file = '../data_samples/questions_sample.json'
        if os.path.exists(questions_file):
            success = import_tool.import_questions_from_json(questions_file)
            if success:
                print("✅ 题目数据导入完成")
            else:
                print("❌ 题目数据导入失败")
        else:
            print("⚠️  题目示例文件不存在，跳过题目导入")
            
    except Exception as e:
        print(f"❌ 题目数据导入失败: {e}")
    
    # 第五步：使用AI生成解析
    print("\n🤖 第五步：使用AI生成解析")
    print("-" * 40)
    
    try:
        # 创建AI解析生成器
        ai_generator = AISolutionGenerator()
        print("✅ AI解析生成器创建成功")
        
        # 获取没有解析的题目
        import_tool.cursor.execute('''
            SELECT q.question_id FROM questions q 
            LEFT JOIN solutions s ON q.question_id = s.question_id 
            WHERE s.question_id IS NULL
        ''')
        questions_without_solutions = [row[0] for row in import_tool.cursor.fetchall()]
        
        if questions_without_solutions:
            print(f"📋 发现 {len(questions_without_solutions)} 个题目需要生成解析")
            
            # 批量生成解析（限制数量避免耗时过长）
            questions_to_process = questions_without_solutions[:3]  # 先处理前3个
            print(f"🚀 开始为 {len(questions_to_process)} 个题目生成AI解析...")
            
            results = ai_generator.batch_generate_solutions(questions_to_process)
            
            if results['solutions']:
                # 保存解析到数据库
                ai_generator.save_solutions_to_db(results['solutions'])
                print(f"✅ AI解析生成完成: 成功 {results['success_count']} 个，失败 {results['failed_count']} 个")
            else:
                print("❌ AI解析生成失败")
        else:
            print("✅ 所有题目都有解析，跳过AI生成")
            
    except Exception as e:
        print(f"❌ AI解析生成失败: {e}")
    
    # 第六步：数据验证和统计
    print("\n🔍 第六步：数据验证和统计")
    print("-" * 40)
    
    try:
        # 获取最终统计
        final_stats = import_tool.get_import_statistics()
        print(f"📊 最终数据库统计:")
        for key, value in final_stats.items():
            if isinstance(value, dict):
                print(f"   {key}:")
                for sub_key, sub_value in value.items():
                    print(f"     {sub_key}: {sub_value}")
            else:
                print(f"   {key}: {value}")
        
        # 验证数据完整性
        issues = import_tool.validate_import_data()
        print(f"\n🔍 数据完整性验证:")
        for issue_type, issue_list in issues.items():
            print(f"   {issue_type}: {len(issue_list)} 个问题")
            if issue_list and len(issue_list) <= 5:  # 只显示前5个
                for issue in issue_list:
                    print(f"     - {issue}")
            elif len(issue_list) > 5:
                print(f"     ... 还有 {len(issue_list) - 5} 个问题")
        
        print("✅ 数据验证完成")
        
    except Exception as e:
        print(f"❌ 数据验证失败: {e}")
    
    # 第七步：生成导入报告
    print("\n📋 第七步：生成导入报告")
    print("-" * 40)
    
    try:
        report = {
            "import_time": datetime.now().isoformat(),
            "database_path": "enhanced_ai_study.db",
            "statistics": final_stats,
            "issues": {k: len(v) for k, v in issues.items()},
            "status": "completed"
        }
        
        report_file = f"import_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 导入报告已保存: {report_file}")
        
    except Exception as e:
        print(f"❌ 生成导入报告失败: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 AI自习室数据获取与导入流程完成！")
    print("\n📋 下一步建议:")
    print("   1. 检查导入的数据是否正确")
    print("   2. 根据需要调整AI解析生成参数")
    print("   3. 导入更多教材和竞赛题目")
    print("   4. 测试前端页面显示效果")
    print("   5. 优化AI导师的推荐算法")
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n✅ 所有任务完成，系统准备就绪！")
    else:
        print("\n❌ 导入过程中遇到错误，请检查日志")
