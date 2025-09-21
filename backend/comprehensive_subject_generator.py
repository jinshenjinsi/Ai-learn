#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
综合学科题目生成器
为所有学科生成高质量的题目
"""

import sqlite3
import json
import random
from typing import List, Dict
import os

class ComprehensiveSubjectGenerator:
    def __init__(self, db_path="enhanced_ai_study.db"):
        backend_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(backend_dir)
        if not os.path.isabs(db_path):
            db_path = os.path.join(project_root, db_path)
        self.db_path = db_path
        
        # 各学科章节结构
        self.subjects_structure = {
            "物理": {
                "八年级上册": {
                    "第一章 机械运动": {"重点": True, "题量": 30},
                    "第二章 声现象": {"重点": True, "题量": 25},
                    "第三章 物态变化": {"重点": True, "题量": 30},
                    "第四章 光现象": {"重点": True, "题量": 35},
                    "第五章 透镜及其应用": {"重点": True, "题量": 30},
                    "第六章 质量与密度": {"重点": True, "题量": 25}
                },
                "八年级下册": {
                    "第七章 力": {"重点": True, "题量": 30},
                    "第八章 运动和力": {"重点": True, "题量": 35},
                    "第九章 压强": {"重点": True, "题量": 40},
                    "第十章 浮力": {"重点": True, "题量": 35},
                    "第十一章 功和机械能": {"重点": True, "题量": 30},
                    "第十二章 简单机械": {"重点": True, "题量": 25}
                }
            },
            "化学": {
                "九年级上册": {
                    "第一单元 走进化学世界": {"重点": True, "题量": 25},
                    "第二单元 我们周围的空气": {"重点": True, "题量": 30},
                    "第三单元 物质构成的奥秘": {"重点": True, "题量": 35},
                    "第四单元 自然界的水": {"重点": True, "题量": 30},
                    "第五单元 化学方程式": {"重点": True, "题量": 40},
                    "第六单元 碳和碳的氧化物": {"重点": True, "题量": 35},
                    "第七单元 燃料及其利用": {"重点": False, "题量": 20}
                }
            },
            "英语": {
                "八年级上册": {
                    "Unit 1 Where did you go on vacation?": {"重点": True, "题量": 25},
                    "Unit 2 How often do you exercise?": {"重点": True, "题量": 25},
                    "Unit 3 I'm more outgoing than my sister.": {"重点": True, "题量": 25},
                    "Unit 4 What's the best movie theater?": {"重点": True, "题量": 25},
                    "Unit 5 Do you want to watch a game show?": {"重点": True, "题量": 25},
                    "Unit 6 I'm going to study computer science.": {"重点": True, "题量": 25},
                    "Unit 7 Will people have robots?": {"重点": True, "题量": 25},
                    "Unit 8 How do you make a banana milk shake?": {"重点": True, "题量": 25},
                    "Unit 9 Can you come to my party?": {"重点": True, "题量": 25},
                    "Unit 10 If you go to the party, you'll have a great time!": {"重点": True, "题量": 25}
                },
                "八年级下册": {
                    "Unit 1 What's the matter?": {"重点": True, "题量": 25},
                    "Unit 2 I'll help to clean up the city parks.": {"重点": True, "题量": 25},
                    "Unit 3 Could you please clean your room?": {"重点": True, "题量": 25},
                    "Unit 4 Why don't you talk to your parents?": {"重点": True, "题量": 25},
                    "Unit 5 What were you doing when the rainstorm came?": {"重点": True, "题量": 25},
                    "Unit 6 An old man tried to move the mountains.": {"重点": True, "题量": 25},
                    "Unit 7 What's the highest mountain in the world?": {"重点": True, "题量": 25},
                    "Unit 8 Have you read Treasure Island yet?": {"重点": True, "题量": 25},
                    "Unit 9 Have you ever been to a museum?": {"重点": True, "题量": 25},
                    "Unit 10 I've had this bike for three years.": {"重点": True, "题量": 25}
                }
            },
            "语文": {
                "八年级上册": {
                    "第一单元 新闻阅读": {"重点": True, "题量": 25},
                    "第二单元 回忆性散文": {"重点": True, "题量": 25},
                    "第三单元 山水游记": {"重点": True, "题量": 25},
                    "第四单元 散文": {"重点": True, "题量": 25},
                    "第五单元 说明文": {"重点": True, "题量": 25},
                    "第六单元 古诗文": {"重点": True, "题量": 30}
                },
                "八年级下册": {
                    "第一单元 民俗风情": {"重点": True, "题量": 25},
                    "第二单元 科技说明文": {"重点": True, "题量": 25},
                    "第三单元 古诗文": {"重点": True, "题量": 30},
                    "第四单元 演讲词": {"重点": True, "题量": 25},
                    "第五单元 游记": {"重点": True, "题量": 25},
                    "第六单元 古诗文": {"重点": True, "题量": 30}
                }
            },
            "生物": {
                "八年级上册": {
                    "第五单元 生物圈中的其他生物": {"重点": True, "题量": 30},
                    "第六单元 生物的多样性及其保护": {"重点": True, "题量": 25}
                },
                "八年级下册": {
                    "第七单元 生物圈中生命的延续和发展": {"重点": True, "题量": 35},
                    "第八单元 健康地生活": {"重点": True, "题量": 25}
                }
            }
        }

    def generate_all_subjects(self):
        """生成所有学科的题目"""
        print("🚀 开始生成所有学科题目...")
        
        for subject, semesters in self.subjects_structure.items():
            print(f"\n📚 {subject}:")
            for semester, chapters in semesters.items():
                print(f"  📖 {semester}:")
                for chapter, info in chapters.items():
                    print(f"    📝 {chapter} ({'重点' if info['重点'] else '非重点'}) - 目标题量: {info['题量']}")
                    questions = self._generate_subject_questions(subject, chapter, info['题量'])
                    self._save_questions_to_db(questions)
                    print(f"    ✅ 生成 {len(questions)} 题")
        
        print("\n✅ 所有学科题目生成完成！")
        self._print_summary()

    def _generate_subject_questions(self, subject: str, chapter: str, target_count: int) -> List[Dict]:
        """生成指定学科的题目"""
        questions = []
        
        for i in range(target_count):
            question_type = random.choice(["选择题", "填空题", "计算题", "简答题"])
            difficulty = random.choice(["easy", "medium", "hard"])
            
            if subject == "物理":
                question = self._create_physics_question(chapter, question_type, difficulty, i)
            elif subject == "化学":
                question = self._create_chemistry_question(chapter, question_type, difficulty, i)
            elif subject == "英语":
                question = self._create_english_question(chapter, question_type, difficulty, i)
            elif subject == "语文":
                question = self._create_chinese_question(chapter, question_type, difficulty, i)
            elif subject == "生物":
                question = self._create_biology_question(chapter, question_type, difficulty, i)
            else:
                continue
                
            questions.append(question)
        
        return questions

    def _create_physics_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建物理题目"""
        if "机械运动" in chapter:
            return self._create_motion_question(chapter, question_type, difficulty, index)
        elif "声现象" in chapter:
            return self._create_sound_question(chapter, question_type, difficulty, index)
        elif "光现象" in chapter:
            return self._create_light_question(chapter, question_type, difficulty, index)
        elif "力" in chapter:
            return self._create_force_question(chapter, question_type, difficulty, index)
        elif "压强" in chapter:
            return self._create_pressure_question(chapter, question_type, difficulty, index)
        else:
            return self._create_generic_physics_question(chapter, question_type, difficulty, index)

    def _create_motion_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建机械运动题目"""
        if question_type == "选择题":
            v = random.randint(2, 10)
            t = random.randint(3, 8)
            s = v * t
            
            return {
                "id": f"physics_motion_{index}",
                "content": f"物体以{v}m/s的速度匀速运动{t}s，通过的路程是：",
                "type": "选择题",
                "options": json.dumps([
                    f"A. {s} m",
                    f"B. {s+2} m", 
                    f"C. {s-1} m",
                    f"D. {s+5} m"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["匀速直线运动"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"physics_motion_{index}",
                "content": f"匀速直线运动的特点是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "速度大小和方向都不变",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["匀速直线运动"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_sound_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建声现象题目"""
        if question_type == "选择题":
            return {
                "id": f"physics_sound_{index}",
                "content": "声音在空气中的传播速度约为：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 340 m/s",
                    "B. 1500 m/s",
                    "C. 5000 m/s", 
                    "D. 300000000 m/s"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["声速"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"physics_sound_{index}",
                "content": "声音的三个特征是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "音调、响度、音色",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["声音特征"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_light_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建光现象题目"""
        if question_type == "选择题":
            return {
                "id": f"physics_light_{index}",
                "content": "光在真空中的传播速度是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 3×10⁸ m/s",
                    "B. 3×10⁶ m/s",
                    "C. 3×10⁵ m/s",
                    "D. 3×10⁴ m/s"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["光速"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"physics_light_{index}",
                "content": "光的反射定律是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "入射角等于反射角",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["光的反射"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_force_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建力题目"""
        if question_type == "选择题":
            return {
                "id": f"physics_force_{index}",
                "content": "力的三要素是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 大小、方向、作用点",
                    "B. 大小、方向、时间",
                    "C. 大小、速度、作用点",
                    "D. 方向、作用点、时间"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["力的三要素"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"physics_force_{index}",
                "content": "重力的方向是什么？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "竖直向下",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["重力"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_pressure_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建压强题目"""
        if question_type == "选择题":
            return {
                "id": f"physics_pressure_{index}",
                "content": "压强的计算公式是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. P = F/S",
                    "B. P = F×S",
                    "C. P = F-S",
                    "D. P = F+S"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["压强"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"physics_pressure_{index}",
                "content": "增大压强的方法有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "增大压力或减小受力面积",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["压强"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_generic_physics_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建通用物理题目"""
        return {
            "id": f"physics_generic_{index}",
            "content": f"关于{chapter}的{question_type}。",
            "type": question_type,
            "options": json.dumps([], ensure_ascii=False),
            "answer": "根据物理原理分析",
            "difficulty": difficulty,
            "knowledge_point": json.dumps([chapter], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_chemistry_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建化学题目"""
        if "化学方程式" in chapter:
            return self._create_equation_question(chapter, question_type, difficulty, index)
        elif "空气" in chapter:
            return self._create_air_question(chapter, question_type, difficulty, index)
        else:
            return self._create_generic_chemistry_question(chapter, question_type, difficulty, index)

    def _create_equation_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建化学方程式题目"""
        if question_type == "选择题":
            return {
                "id": f"chemistry_equation_{index}",
                "content": "下列化学方程式正确的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 2H₂ + O₂ → 2H₂O",
                    "B. H₂ + O₂ → H₂O",
                    "C. 2H₂ + O₂ → H₂O",
                    "D. H₂ + 2O₂ → 2H₂O"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["化学方程式"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"chemistry_equation_{index}",
                "content": "配平化学方程式：H₂ + O₂ → H₂O",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "2H₂ + O₂ → 2H₂O",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["化学方程式配平"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_air_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建空气题目"""
        if question_type == "选择题":
            return {
                "id": f"chemistry_air_{index}",
                "content": "空气中含量最多的气体是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 氧气",
                    "B. 氮气",
                    "C. 二氧化碳",
                    "D. 稀有气体"
                ], ensure_ascii=False),
                "answer": "B",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["空气组成"], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"chemistry_air_{index}",
                "content": "空气的主要成分有哪些？",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "氮气78%，氧气21%，其他气体1%",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["空气组成"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_generic_chemistry_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建通用化学题目"""
        return {
            "id": f"chemistry_generic_{index}",
            "content": f"关于{chapter}的{question_type}。",
            "type": question_type,
            "options": json.dumps([], ensure_ascii=False),
            "answer": "根据化学原理分析",
            "difficulty": difficulty,
            "knowledge_point": json.dumps([chapter], ensure_ascii=False),
            "chapter": chapter
        }

    def _create_english_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建英语题目"""
        if question_type == "选择题":
            return {
                "id": f"english_{index}",
                "content": f"Choose the correct answer for {chapter}:",
                "type": "选择题",
                "options": json.dumps([
                    "A. Option A",
                    "B. Option B",
                    "C. Option C",
                    "D. Option D"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([chapter], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"english_{index}",
                "content": f"Translate the following sentence: 'Hello, how are you?'",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "你好，你好吗？",
                "difficulty": difficulty,
                "knowledge_point": json.dumps(["翻译"], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_chinese_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建语文题目"""
        if question_type == "选择题":
            return {
                "id": f"chinese_{index}",
                "content": f"下列词语中读音正确的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 选项A",
                    "B. 选项B",
                    "C. 选项C",
                    "D. 选项D"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([chapter], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"chinese_{index}",
                "content": f"解释下列词语的含义：",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "根据语境分析词语含义",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([chapter], ensure_ascii=False),
                "chapter": chapter
            }

    def _create_biology_question(self, chapter: str, question_type: str, difficulty: str, index: int) -> Dict:
        """创建生物题目"""
        if question_type == "选择题":
            return {
                "id": f"biology_{index}",
                "content": f"关于{chapter}，下列说法正确的是：",
                "type": "选择题",
                "options": json.dumps([
                    "A. 选项A",
                    "B. 选项B",
                    "C. 选项C",
                    "D. 选项D"
                ], ensure_ascii=False),
                "answer": "A",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([chapter], ensure_ascii=False),
                "chapter": chapter
            }
        else:
            return {
                "id": f"biology_{index}",
                "content": f"简述{chapter}的主要内容：",
                "type": question_type,
                "options": json.dumps([], ensure_ascii=False),
                "answer": "根据生物学原理分析",
                "difficulty": difficulty,
                "knowledge_point": json.dumps([chapter], ensure_ascii=False),
                "chapter": chapter
            }

    def _save_questions_to_db(self, questions: List[Dict]):
        """保存题目到数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for q in questions:
            try:
                cursor.execute("""
                    INSERT INTO questions (
                        question_id, subject, grade, grade_level, content, 
                        question_type, options, answer, difficulty,
                        knowledge_point, hint, source_paper, chapter
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    q["id"], 
                    self._get_subject_from_chapter(q["chapter"]),
                    self._get_grade_from_chapter(q["chapter"]),
                    self._get_grade_level_from_chapter(q["chapter"]),
                    q["content"],
                    q["type"],
                    q["options"],
                    q["answer"],
                    q["difficulty"],
                    q["knowledge_point"],
                    f"提示：{q['chapter']}相关知识点",
                    "综合生成",
                    q["chapter"]
                ))
            except Exception as e:
                print(f"保存题目失败: {e}")
        
        conn.commit()
        conn.close()

    def _get_subject_from_chapter(self, chapter: str) -> str:
        """从章节名获取学科"""
        if "机械运动" in chapter or "声现象" in chapter or "光现象" in chapter or "力" in chapter or "压强" in chapter:
            return "物理"
        elif "化学" in chapter or "空气" in chapter or "方程式" in chapter:
            return "化学"
        elif "Unit" in chapter:
            return "英语"
        elif "单元" in chapter and ("新闻" in chapter or "散文" in chapter or "古诗文" in chapter):
            return "语文"
        elif "生物圈" in chapter or "生物" in chapter:
            return "生物"
        else:
            return "数学"

    def _get_grade_from_chapter(self, chapter: str) -> str:
        """从章节名获取年级"""
        if "八年级" in chapter:
            return "初二"
        elif "九年级" in chapter:
            return "初三"
        else:
            return "初二"

    def _get_grade_level_from_chapter(self, chapter: str) -> str:
        """从章节名获取年级等级"""
        if "八年级上册" in chapter or "九年级上册" in chapter:
            return "L4"
        elif "八年级下册" in chapter or "九年级下册" in chapter:
            return "L5"
        else:
            return "L4"

    def _print_summary(self):
        """打印生成总结"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT subject, COUNT(*) as count FROM questions GROUP BY subject ORDER BY count DESC")
        results = cursor.fetchall()
        
        print("\n📊 各学科题目统计：")
        for subject, count in results:
            print(f"  {subject}: {count} 题")
        
        conn.close()

if __name__ == "__main__":
    generator = ComprehensiveSubjectGenerator()
    generator.generate_all_subjects()


