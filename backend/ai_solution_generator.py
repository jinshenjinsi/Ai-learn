#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI解析生成器
使用本地LLM为题目自动生成详细解析
"""

import requests
import json
import sqlite3
from typing import Dict, Any, Optional
from datetime import datetime

class AISolutionGenerator:
    def __init__(self, ollama_url="http://localhost:11434/api/generate", db_path="enhanced_ai_study.db"):
        self.ollama_url = ollama_url
        self.db_path = db_path
        self.model = "qwen2.5:7b"  # 使用教育优化的模型
    
    def generate_solution_for_question(self, question_id: str) -> Optional[Dict[str, Any]]:
        """为指定题目生成AI解析"""
        try:
            # 获取题目信息
            question_info = self._get_question_info(question_id)
            if not question_info:
                print(f"❌ 未找到题目ID: {question_id}")
                return None
            
            # 构建AI提示词
            prompt = self._build_solution_prompt(question_info)
            
            # 调用AI生成解析
            ai_response = self._call_ai_model(prompt)
            if not ai_response:
                return None
            
            # 解析AI响应并构建解析数据
            solution_data = self._parse_ai_response(ai_response, question_id, question_info)
            
            return solution_data
            
        except Exception as e:
            print(f"❌ 生成题目解析失败: {e}")
            return None
    
    def _get_question_info(self, question_id: str) -> Optional[Dict[str, Any]]:
        """从数据库获取题目信息"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM questions WHERE question_id = ?', (question_id,))
            row = cursor.fetchone()
            
            conn.close()
            
            if row:
                return dict(row)
            return None
            
        except Exception as e:
            print(f"❌ 获取题目信息失败: {e}")
            return None
    
    def _build_solution_prompt(self, question_info: Dict[str, Any]) -> str:
        """构建AI解析提示词"""
        prompt = f"""你是一位专业的{question_info['subject']}教师，请为以下题目生成详细的解题解析。

题目信息：
- 学科：{question_info['subject']}
- 年级：{question_info['grade']}
- 章节：{question_info['chapter']}
- 知识点：{question_info['knowledge_point']}
- 题型：{question_info['question_type']}
- 难度：{question_info['difficulty']}

题目内容：
{question_info['content']}

正确答案：
{question_info['answer']}

请生成包含以下内容的详细解析，并以JSON格式返回：

{{
    "knowledge_points": ["知识点1", "知识点2"],
    "step_by_step_solution": "详细的解题步骤，分步骤说明",
    "key_concepts": "关键概念和公式",
    "common_mistakes": "学生常犯的错误",
    "tips": "解题技巧和注意事项",
    "related_topics": ["相关知识点1", "相关知识点2"]
}}

要求：
1. 解析要详细、准确、易懂
2. 适合{question_info['grade']}学生的理解水平
3. 包含解题思路和关键步骤
4. 指出常见错误和注意事项
5. 提供实用的解题技巧

请直接返回JSON格式的解析，不要包含其他文字。"""

        return prompt
    
    def _call_ai_model(self, prompt: str) -> Optional[str]:
        """调用AI模型生成解析"""
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,  # 降低随机性，提高准确性
                    "top_p": 0.9,
                    "max_tokens": 1000
                }
            }
            
            response = requests.post(
                self.ollama_url,
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', '')
            else:
                print(f"❌ AI模型调用失败: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ 调用AI模型失败: {e}")
            return None
    
    def _parse_ai_response(self, ai_response: str, question_id: str, question_info: Dict[str, Any]) -> Dict[str, Any]:
        """解析AI响应并构建解析数据"""
        try:
            # 尝试解析JSON
            if ai_response.strip().startswith('{'):
                solution_json = json.loads(ai_response.strip())
            else:
                # 如果不是JSON格式，尝试提取JSON部分
                start_idx = ai_response.find('{')
                end_idx = ai_response.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    json_str = ai_response[start_idx:end_idx]
                    solution_json = json.loads(json_str)
                else:
                    # 如果无法解析JSON，使用默认格式
                    solution_json = {
                        "knowledge_points": [question_info['knowledge_point']],
                        "step_by_step_solution": ai_response,
                        "key_concepts": "请参考教材相关内容",
                        "common_mistakes": "请注意审题和计算准确性",
                        "tips": "多练习类似题目",
                        "related_topics": []
                    }
            
            # 构建解析数据
            solution_data = {
                'question_id': question_id,
                'knowledge_points': solution_json.get('knowledge_points', [question_info['knowledge_point']]),
                'step_by_step_solution': solution_json.get('step_by_step_solution', ai_response),
                'key_concepts': solution_json.get('key_concepts', ''),
                'common_mistakes': solution_json.get('common_mistakes', ''),
                'tips': solution_json.get('tips', ''),
                'related_questions': solution_json.get('related_topics', []),
                'ai_generated': True,
                'rating': 4.5  # AI生成的解析默认评分
            }
            
            return solution_data
            
        except json.JSONDecodeError as e:
            print(f"❌ 解析AI响应JSON失败: {e}")
            # 返回默认解析数据
            return {
                'question_id': question_id,
                'knowledge_points': [question_info['knowledge_point']],
                'step_by_step_solution': ai_response,
                'key_concepts': "请参考教材相关内容",
                'common_mistakes': "请注意审题和计算准确性",
                'tips': "多练习类似题目",
                'related_questions': [],
                'ai_generated': True,
                'rating': 4.0
            }
        except Exception as e:
            print(f"❌ 处理AI响应失败: {e}")
            return None
    
    def batch_generate_solutions(self, question_ids: list) -> Dict[str, Any]:
        """批量生成题目解析"""
        results = {
            'success_count': 0,
            'failed_count': 0,
            'failed_questions': [],
            'solutions': []
        }
        
        print(f"🚀 开始批量生成 {len(question_ids)} 个题目的解析...")
        
        for i, question_id in enumerate(question_ids, 1):
            print(f"📝 正在生成第 {i}/{len(question_ids)} 个解析: {question_id}")
            
            solution_data = self.generate_solution_for_question(question_id)
            if solution_data:
                results['solutions'].append(solution_data)
                results['success_count'] += 1
                print(f"   ✅ 成功生成解析")
            else:
                results['failed_questions'].append(question_id)
                results['failed_count'] += 1
                print(f"   ❌ 生成解析失败")
        
        print(f"\n📊 批量生成完成:")
        print(f"   ✅ 成功: {results['success_count']} 个")
        print(f"   ❌ 失败: {results['failed_count']} 个")
        
        return results
    
    def save_solutions_to_db(self, solutions: list) -> bool:
        """将生成的解析保存到数据库"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            success_count = 0
            for solution in solutions:
                try:
                    cursor.execute('''
                        INSERT OR REPLACE INTO solutions 
                        (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, related_questions, ai_generated, rating)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        solution['question_id'],
                        json.dumps(solution['knowledge_points']),
                        solution['step_by_step_solution'],
                        solution['key_concepts'],
                        solution['common_mistakes'],
                        solution['tips'],
                        json.dumps(solution['related_questions']),
                        solution['ai_generated'],
                        solution['rating']
                    ))
                    success_count += 1
                except Exception as e:
                    print(f"❌ 保存解析失败 {solution['question_id']}: {e}")
            
            conn.commit()
            conn.close()
            
            print(f"✅ 成功保存 {success_count} 个解析到数据库")
            return True
            
        except Exception as e:
            print(f"❌ 保存解析到数据库失败: {e}")
            return False

def main():
    """主函数 - 示例用法"""
    print("🚀 AI解析生成器启动")
    
    # 创建AI解析生成器
    generator = AISolutionGenerator()
    
    # 示例：为单个题目生成解析
    question_id = "MATH_L3_001"
    print(f"\n📝 为题目 {question_id} 生成解析...")
    
    solution = generator.generate_solution_for_question(question_id)
    if solution:
        print("✅ 解析生成成功:")
        print(f"   知识点: {solution['knowledge_points']}")
        print(f"   解题步骤: {solution['step_by_step_solution'][:100]}...")
        print(f"   关键概念: {solution['key_concepts']}")
        print(f"   解题技巧: {solution['tips']}")
        
        # 保存到数据库
        generator.save_solutions_to_db([solution])
    else:
        print("❌ 解析生成失败")
    
    print(f"\n✅ AI解析生成器准备就绪！")

if __name__ == "__main__":
    main()
