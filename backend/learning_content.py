#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学习内容管理系统
根据年级和学科提供真实的学习内容
"""

class LearningContentManager:
    def __init__(self):
        self.content_db = self._init_content_database()
    
    def _init_content_database(self):
        """初始化学习内容数据库"""
        return {
            'L1': {  # 小学低年级 (8-9岁)
                'grade': '小学三年级-四年级',
                'age_range': '8-9岁',
                'subjects': {
                    '数学': {
                        'description': '基础数学概念和运算',
                        'topics': {
                            '数的认识': {
                                'description': '认识1000以内的数，数的组成和分解',
                                'lessons': [
                                    {'title': '认识100以内的数', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '数的顺序和比较', 'difficulty': 'easy', 'duration': 25},
                                    {'title': '数的组成和分解', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '认识1000以内的数', 'difficulty': 'medium', 'duration': 40}
                                ],
                                'progress': 0
                            },
                            '加减法': {
                                'description': '1000以内的加减法运算',
                                'lessons': [
                                    {'title': '两位数加减法', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '三位数加减法', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '加减法应用题', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '加减法混合运算', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            },
                            '乘除法': {
                                'description': '表内乘除法运算',
                                'lessons': [
                                    {'title': '乘法口诀表', 'difficulty': 'easy', 'duration': 40},
                                    {'title': '表内乘法', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '表内除法', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '乘除法应用题', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '语文': {
                        'description': '基础语文知识和阅读能力',
                        'topics': {
                            '识字写字': {
                                'description': '认识常用汉字，学习写字',
                                'lessons': [
                                    {'title': '认识常用汉字', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '汉字的笔顺', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '汉字的偏旁部首', 'difficulty': 'medium', 'duration': 40}
                                ],
                                'progress': 0
                            },
                            '阅读理解': {
                                'description': '培养阅读理解能力',
                                'lessons': [
                                    {'title': '短文阅读', 'difficulty': 'easy', 'duration': 25},
                                    {'title': '理解文章大意', 'difficulty': 'medium', 'duration': 30},
                                    {'title': '提取关键信息', 'difficulty': 'medium', 'duration': 35}
                                ],
                                'progress': 0
                            }
                        }
                    }
                }
            },
            'L2': {  # 小学高年级 (10-11岁)
                'grade': '小学五年级-六年级',
                'age_range': '10-11岁',
                'subjects': {
                    '数学': {
                        'description': '整数、小数、分数的运算',
                        'topics': {
                            '小数运算': {
                                'description': '小数的认识和运算',
                                'lessons': [
                                    {'title': '小数的意义', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '小数的读写', 'difficulty': 'medium', 'duration': 25},
                                    {'title': '小数的加减法', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '小数的乘除法', 'difficulty': 'hard', 'duration': 40}
                                ],
                                'progress': 0
                            },
                            '分数运算': {
                                'description': '分数的认识和运算',
                                'lessons': [
                                    {'title': '分数的意义', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '分数的加减法', 'difficulty': 'hard', 'duration': 40},
                                    {'title': '分数的乘除法', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            },
                            '几何初步': {
                                'description': '平面图形的认识',
                                'lessons': [
                                    {'title': '认识平面图形', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '图形的周长', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '图形的面积', 'difficulty': 'hard', 'duration': 40}
                                ],
                                'progress': 0
                            }
                        }
                    }
                }
            },
            'L3': {  # 初中低年级 (12-13岁)
                'grade': '初中一年级',
                'age_range': '12-13岁',
                'subjects': {
                    '数学': {
                        'description': '代数基础、几何初步',
                        'topics': {
                            '有理数': {
                                'description': '有理数的概念和运算',
                                'lessons': [
                                    {'title': '有理数的概念', 'difficulty': 'easy', 'duration': 35},
                                    {'title': '有理数的加法', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '有理数的减法', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '有理数的乘除法', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            },
                            '一元一次方程': {
                                'description': '一元一次方程的解法',
                                'lessons': [
                                    {'title': '方程的概念', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '等式的性质', 'difficulty': 'medium', 'duration': 30},
                                    {'title': '一元一次方程的解法', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '一元一次方程的应用', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            },
                            '几何图形': {
                                'description': '点、线、面的认识',
                                'lessons': [
                                    {'title': '点、线、面', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '角的概念', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '相交线与平行线', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '物理': {
                        'description': '物理现象和基础概念',
                        'topics': {
                            '声现象': {
                                'description': '声音的产生和传播',
                                'lessons': [
                                    {'title': '声音的产生', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '声音的传播', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '声音的特性', 'difficulty': 'medium', 'duration': 40}
                                ],
                                'progress': 0
                            },
                            '光现象': {
                                'description': '光的直线传播和反射',
                                'lessons': [
                                    {'title': '光的直线传播', 'difficulty': 'easy', 'duration': 30},
                                    {'title': '光的反射', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '平面镜成像', 'difficulty': 'hard', 'duration': 40}
                                ],
                                'progress': 0
                            }
                        }
                    }
                }
            },
            'L4': {  # 初中高年级 (14-15岁)
                'grade': '初中二三年级',
                'age_range': '14-15岁',
                'subjects': {
                    '数学': {
                        'description': '代数、几何、函数',
                        'topics': {
                            '二次根式': {
                                'description': '二次根式的概念和运算',
                                'lessons': [
                                    {'title': '二次根式的概念', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '二次根式的性质', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '二次根式的运算', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '二次根式的化简', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            },
                            '一元二次方程': {
                                'description': '一元二次方程的解法',
                                'lessons': [
                                    {'title': '一元二次方程的概念', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '配方法', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '公式法', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '因式分解法', 'difficulty': 'hard', 'duration': 40}
                                ],
                                'progress': 0
                            },
                            '二次函数': {
                                'description': '二次函数的图像和性质',
                                'lessons': [
                                    {'title': '二次函数的概念', 'difficulty': 'hard', 'duration': 40},
                                    {'title': '二次函数的图像', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '二次函数的性质', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '二次函数的应用', 'difficulty': 'hard', 'duration': 55}
                                ],
                                'progress': 0
                            },
                            '几何证明': {
                                'description': '三角形、四边形的性质',
                                'lessons': [
                                    {'title': '全等三角形', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '等腰三角形', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '直角三角形', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '平行四边形', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '物理': {
                        'description': '力学、电学基础',
                        'topics': {
                            '力': {
                                'description': '力的概念和性质',
                                'lessons': [
                                    {'title': '力的概念', 'difficulty': 'medium', 'duration': 35},
                                    {'title': '重力', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '弹力', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '摩擦力', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            },
                            '压强': {
                                'description': '压强的概念和计算',
                                'lessons': [
                                    {'title': '压强的概念', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '液体压强', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '大气压强', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            },
                            '浮力': {
                                'description': '浮力的概念和阿基米德原理',
                                'lessons': [
                                    {'title': '浮力的概念', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '阿基米德原理', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '物体的浮沉', 'difficulty': 'hard', 'duration': 45}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '化学': {
                        'description': '化学基础知识和实验',
                        'topics': {
                            '化学方程式': {
                                'description': '化学方程式的书写和配平',
                                'lessons': [
                                    {'title': '化学方程式的概念', 'difficulty': 'medium', 'duration': 40},
                                    {'title': '化学方程式的书写', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '化学方程式的配平', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            },
                            '酸碱盐': {
                                'description': '酸碱盐的性质和反应',
                                'lessons': [
                                    {'title': '酸的性质', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '碱的性质', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '盐的性质', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '酸碱盐的反应', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            }
                        }
                    }
                }
            },
            'L5': {  # 高中阶段 (16-18岁)
                'grade': '高中一二三年级',
                'age_range': '16-18岁',
                'subjects': {
                    '数学': {
                        'description': '高等数学基础',
                        'topics': {
                            '函数': {
                                'description': '函数的性质和图像',
                                'lessons': [
                                    {'title': '函数的概念', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '函数的性质', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '指数函数', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '对数函数', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            },
                            '三角函数': {
                                'description': '三角函数的性质和图像',
                                'lessons': [
                                    {'title': '任意角的三角函数', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '三角函数的图像', 'difficulty': 'hard', 'duration': 55},
                                    {'title': '三角恒等变换', 'difficulty': 'hard', 'duration': 60}
                                ],
                                'progress': 0
                            },
                            '导数': {
                                'description': '导数的概念和应用',
                                'lessons': [
                                    {'title': '导数的概念', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '导数的运算', 'difficulty': 'hard', 'duration': 55},
                                    {'title': '导数的应用', 'difficulty': 'hard', 'duration': 60}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '物理': {
                        'description': '高中物理力学、电学',
                        'topics': {
                            '牛顿运动定律': {
                                'description': '牛顿三定律的应用',
                                'lessons': [
                                    {'title': '牛顿第一定律', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '牛顿第二定律', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '牛顿第三定律', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '牛顿定律的应用', 'difficulty': 'hard', 'duration': 55}
                                ],
                                'progress': 0
                            },
                            '电场': {
                                'description': '电场的基本概念和性质',
                                'lessons': [
                                    {'title': '电荷和电场', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '电场强度', 'difficulty': 'hard', 'duration': 55},
                                    {'title': '电势和电势能', 'difficulty': 'hard', 'duration': 55}
                                ],
                                'progress': 0
                            }
                        }
                    },
                    '化学': {
                        'description': '高中化学基础知识',
                        'topics': {
                            '化学反应原理': {
                                'description': '化学反应的能量变化和速率',
                                'lessons': [
                                    {'title': '化学反应的能量变化', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '化学反应速率', 'difficulty': 'hard', 'duration': 55},
                                    {'title': '化学平衡', 'difficulty': 'hard', 'duration': 60}
                                ],
                                'progress': 0
                            },
                            '有机化学': {
                                'description': '有机化合物的结构和性质',
                                'lessons': [
                                    {'title': '烷烃', 'difficulty': 'hard', 'duration': 45},
                                    {'title': '烯烃和炔烃', 'difficulty': 'hard', 'duration': 50},
                                    {'title': '芳香烃', 'difficulty': 'hard', 'duration': 50}
                                ],
                                'progress': 0
                            }
                        }
                    }
                }
            }
        }
    
    def get_content_by_level(self, level):
        """根据等级获取学习内容"""
        return self.content_db.get(level, {})
    
    def get_subjects_by_level(self, level):
        """获取指定等级的所有学科"""
        content = self.get_content_by_level(level)
        return list(content.get('subjects', {}).keys())
    
    def get_topics_by_subject(self, level, subject):
        """获取指定学科的所有主题"""
        content = self.get_content_by_level(level)
        subjects = content.get('subjects', {})
        subject_data = subjects.get(subject, {})
        return list(subject_data.get('topics', {}).keys())
    
    def get_lessons_by_topic(self, level, subject, topic):
        """获取指定主题的所有课程"""
        content = self.get_content_by_level(level)
        subjects = content.get('subjects', {})
        subject_data = subjects.get(subject, {})
        topics = subject_data.get('topics', {})
        topic_data = topics.get(topic, {})
        return topic_data.get('lessons', [])
    
    def get_learning_plan(self, level, subject=None):
        """获取学习计划"""
        content = self.get_content_by_level(level)
        if not content:
            return {}
        
        plan = {
            'level_info': {
                'level': level,
                'grade': content.get('grade', ''),
                'age_range': content.get('age_range', '')
            },
            'subjects': {}
        }
        
        subjects = content.get('subjects', {})
        for subj_name, subj_data in subjects.items():
            if subject and subj_name != subject:
                continue
                
            plan['subjects'][subj_name] = {
                'description': subj_data.get('description', ''),
                'topics': {}
            }
            
            topics = subj_data.get('topics', {})
            for topic_name, topic_data in topics.items():
                lessons = topic_data.get('lessons', [])
                total_lessons = len(lessons)
                total_duration = sum(lesson.get('duration', 0) for lesson in lessons)
                
                plan['subjects'][subj_name]['topics'][topic_name] = {
                    'description': topic_data.get('description', ''),
                    'total_lessons': total_lessons,
                    'total_duration': total_duration,
                    'lessons': lessons,
                    'progress': topic_data.get('progress', 0)
                }
        
        return plan
    
    def get_weekly_schedule(self, level, subject):
        """生成周学习计划"""
        plan = self.get_learning_plan(level, subject)
        if not plan or subject not in plan['subjects']:
            return {}
        
        subject_data = plan['subjects'][subject]
        topics = subject_data['topics']
        
        # 生成7天的学习计划
        schedule = {
            'monday': [],
            'tuesday': [],
            'wednesday': [],
            'thursday': [],
            'friday': [],
            'saturday': [],
            'sunday': []
        }
        
        days = list(schedule.keys())
        topic_names = list(topics.keys())
        
        # 为每天分配学习内容
        for i, day in enumerate(days):
            if i < len(topic_names):
                topic_name = topic_names[i]
                topic_data = topics[topic_name]
                lessons = topic_data['lessons'][:2]  # 每天最多2节课
                
                schedule[day] = [
                    {
                        'subject': subject,
                        'topic': topic_name,
                        'lesson': lesson['title'],
                        'duration': lesson['duration'],
                        'difficulty': lesson['difficulty']
                    }
                    for lesson in lessons
                ]
        
        return schedule

# 创建全局实例
learning_content = LearningContentManager()

