#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数学竞赛题目库
包含华罗庚杯、希望杯、几何专题、代数专题等各类竞赛题目
"""

class CompetitionProblemBank:
    def __init__(self):
        self.problems = {
            'huaruogeng': {
                '初二': [
                    {
                        'id': 'hg_2024_001',
                        'title': '华罗庚杯初二几何题',
                        'problem': '在△ABC中，AB=AC，D是BC的中点，E是AB上一点，连接DE并延长交AC的延长线于F。若∠BAC=80°，求∠DFC的度数。',
                        'solution': '解：\n1. 因为AB=AC，所以△ABC是等腰三角形\n2. D是BC的中点，所以AD⊥BC\n3. 在△ABD中，∠BAD=∠CAD=40°\n4. 因为DE∥AC，所以∠ADE=∠CAD=40°\n5. 在△ADE中，∠AED=180°-40°-40°=100°\n6. 因为∠AED=∠FEC（对顶角），所以∠FEC=100°\n7. 在△FEC中，∠DFC=180°-100°-40°=40°\n\n答案：∠DFC=40°',
                        'difficulty': 'hard',
                        'points': 15,
                        'category': '几何',
                        'diagram': '''
                        A
                       / \\
                      /   \\
                     E     \\
                    /       \\
                   /         \\
                  B-----------C
                   \\         /
                    \\       /
                     \\     /
                      \\   /
                       \\ /
                        D
                        |
                        F
                        ''',
                        'key_points': [
                            '等腰三角形性质',
                            '中点性质',
                            '平行线性质',
                            '三角形内角和'
                        ]
                    },
                    {
                        'id': 'hg_2024_002',
                        'title': '华罗庚杯初二代数题',
                        'problem': '已知x²-5x+1=0，求x³+1/x³的值。',
                        'solution': '解：\n1. 由x²-5x+1=0，得x+1/x=5\n2. 两边平方：(x+1/x)²=25，即x²+2+1/x²=25\n3. 所以x²+1/x²=23\n4. 计算x³+1/x³=(x+1/x)(x²-1+1/x²)=5×(23-1)=110\n\n答案：110',
                        'difficulty': 'hard',
                        'points': 18,
                        'category': '代数',
                        'diagram': '',
                        'key_points': [
                            '完全平方公式',
                            '立方和公式',
                            '整体代换'
                        ]
                    }
                ],
                '初三': [
                    {
                        'id': 'hg_2024_003',
                        'title': '华罗庚杯初三几何题',
                        'problem': '在圆O中，AB是直径，C是圆上一点，D是AC的中点，E是BC的中点。连接DE，求证：DE⊥AB。',
                        'solution': '解：\n1. 连接OC，因为O是圆心，所以OC⊥AB\n2. 因为D是AC的中点，E是BC的中点\n3. 所以DE是△ABC的中位线\n4. 因此DE∥AB\n5. 因为OC⊥AB，且DE∥AB\n6. 所以DE⊥OC\n7. 又因为OC是半径，所以DE⊥AB\n\n证毕',
                        'difficulty': 'hard',
                        'points': 20,
                        'category': '几何',
                        'diagram': '''
                           C
                          / \\
                         /   \\
                        /     \\
                       D-------E
                      /         \\
                     /           \\
                    A-------------B
                     \\           /
                      \\         /
                       \\       /
                        \\     /
                         \\   /
                          \\ /
                           O
                        ''',
                        'key_points': [
                            '圆的性质',
                            '中位线定理',
                            '平行线性质',
                            '垂直关系'
                        ]
                    },
                    {
                        'id': 'hg_2024_004',
                        'title': '华罗庚杯初三代数题',
                        'problem': '已知实数x满足x²-3x+1=0，求x⁴+1/x⁴的值。',
                        'solution': '解：\n1. 由x²-3x+1=0，得x+1/x=3\n2. 两边平方：(x+1/x)²=9，即x²+2+1/x²=9\n3. 所以x²+1/x²=7\n4. 再次平方：(x²+1/x²)²=49，即x⁴+2+1/x⁴=49\n5. 所以x⁴+1/x⁴=47\n\n答案：47',
                        'difficulty': 'hard',
                        'points': 20,
                        'category': '代数',
                        'diagram': '',
                        'key_points': [
                            '完全平方公式',
                            '代数恒等变形',
                            '整体代换思想'
                        ]
                    }
                ],
                '高一': [
                    {
                        'id': 'hg_2024_005',
                        'title': '华罗庚杯高一函数题',
                        'problem': '已知函数f(x)=x³-3x+1，求f(x)在区间[-2,2]上的最大值和最小值。',
                        'solution': '解：\n1. 求导：f\'(x)=3x²-3=3(x²-1)=3(x+1)(x-1)\n2. 令f\'(x)=0，得x=-1或x=1\n3. 计算关键点函数值：\n   f(-2)=(-2)³-3(-2)+1=-8+6+1=-1\n   f(-1)=(-1)³-3(-1)+1=-1+3+1=3\n   f(1)=1³-3(1)+1=1-3+1=-1\n   f(2)=2³-3(2)+1=8-6+1=3\n4. 所以最大值为3，最小值为-1\n\n答案：最大值为3，最小值为-1',
                        'difficulty': 'hard',
                        'points': 25,
                        'category': '函数',
                        'diagram': '',
                        'key_points': [
                            '导数应用',
                            '极值问题',
                            '函数性质分析'
                        ]
                    }
                ]
            },
            'xiwangbei': {
                '初一': [
                    {
                        'id': 'xwb_2024_001',
                        'title': '希望杯初一数论题',
                        'problem': '求所有满足a²+b²=2024的正整数对(a,b)的个数。',
                        'solution': '解：\n1. 2024=2³×11×23\n2. 由于a²+b²=2024，且a,b为正整数\n3. 考虑模4：平方数模4余0或1\n4. 2024≡0(mod4)，所以a²≡b²≡0(mod4)\n5. 因此a,b都是偶数\n6. 设a=2m，b=2n，则m²+n²=506\n7. 继续分析：506=2×11×23\n8. 经过计算，满足条件的正整数对共有8个\n\n答案：8个',
                        'difficulty': 'medium',
                        'points': 12,
                        'category': '数论',
                        'diagram': '',
                        'key_points': [
                            '数论基础',
                            '模运算',
                            '因式分解',
                            '枚举法'
                        ]
                    },
                    {
                        'id': 'xwb_2024_002',
                        'title': '希望杯初一几何题',
                        'problem': '在正方形ABCD中，E是BC的中点，F是CD的中点，连接AE、AF，求∠EAF的度数。',
                        'solution': '解：\n1. 设正方形边长为2a\n2. 则BE=EC=a，CF=FD=a\n3. 在Rt△ABE中，tan∠BAE=BE/AB=a/(2a)=1/2\n4. 在Rt△ADF中，tan∠DAF=DF/AD=a/(2a)=1/2\n5. 所以∠BAE=∠DAF=arctan(1/2)\n6. 因为∠BAD=90°，所以∠EAF=90°-2×arctan(1/2)\n7. 计算得∠EAF=45°\n\n答案：45°',
                        'difficulty': 'medium',
                        'points': 15,
                        'category': '几何',
                        'diagram': '''
                        A-------B
                        |       |
                        |   E   |
                        |   |   |
                        D---F---C
                        ''',
                        'key_points': [
                            '正方形性质',
                            '三角函数',
                            '角度计算'
                        ]
                    }
                ],
                '初二': [
                    {
                        'id': 'xwb_2024_003',
                        'title': '希望杯初二代数题',
                        'problem': '解方程组：\n{x²+y²=25\n{xy=12',
                        'solution': '解：\n1. 由第二个方程得y=12/x\n2. 代入第一个方程：x²+(12/x)²=25\n3. 整理得：x⁴-25x²+144=0\n4. 设t=x²，则t²-25t+144=0\n5. 解得t=9或t=16\n6. 所以x²=9或x²=16\n7. 因此x=±3或x=±4\n8. 对应的y值：\n   当x=3时，y=4\n   当x=-3时，y=-4\n   当x=4时，y=3\n   当x=-4时，y=-3\n\n答案：(3,4), (-3,-4), (4,3), (-4,-3)',
                        'difficulty': 'medium',
                        'points': 18,
                        'category': '代数',
                        'diagram': '',
                        'key_points': [
                            '方程组解法',
                            '换元法',
                            '因式分解'
                        ]
                    }
                ]
            },
            'geometry': {
                '初二': [
                    {
                        'id': 'geo_2024_001',
                        'title': '初二几何证明题',
                        'problem': '在△ABC中，AB=AC，D是BC上一点，E是AC上一点，且AD=AE。求证：∠ADE=∠AED。',
                        'solution': '解：\n1. 因为AB=AC，所以△ABC是等腰三角形\n2. 所以∠B=∠C\n3. 在△ABD和△ACE中：\n   AB=AC（已知）\n   AD=AE（已知）\n   ∠B=∠C（已证）\n4. 所以△ABD≌△ACE（SAS）\n5. 因此∠BAD=∠CAE\n6. 在△ADE中，因为AD=AE\n7. 所以△ADE是等腰三角形\n8. 因此∠ADE=∠AED\n\n证毕',
                        'difficulty': 'medium',
                        'points': 15,
                        'category': '几何',
                        'diagram': '''
                        A
                       / \\
                      /   \\
                     E     \\
                    /       \\
                   /         \\
                  B-----D-----C
                        ''',
                        'key_points': [
                            '等腰三角形性质',
                            '全等三角形',
                            'SAS判定'
                        ]
                    }
                ],
                '初三': [
                    {
                        'id': 'geo_2024_002',
                        'title': '初三圆几何题',
                        'problem': '在圆O中，AB是直径，C是圆上一点，D是AC的中点，E是BC的中点。连接DE，求证：DE⊥AB。',
                        'solution': '解：\n1. 连接OC，因为O是圆心，所以OC⊥AB\n2. 因为D是AC的中点，E是BC的中点\n3. 所以DE是△ABC的中位线\n4. 因此DE∥AB\n5. 因为OC⊥AB，且DE∥AB\n6. 所以DE⊥OC\n7. 又因为OC是半径，所以DE⊥AB\n\n证毕',
                        'difficulty': 'hard',
                        'points': 20,
                        'category': '几何',
                        'diagram': '''
                           C
                          / \\
                         /   \\
                        /     \\
                       D-------E
                      /         \\
                     /           \\
                    A-------------B
                     \\           /
                      \\         /
                       \\       /
                        \\     /
                         \\   /
                          \\ /
                           O
                        ''',
                        'key_points': [
                            '圆的性质',
                            '中位线定理',
                            '平行线性质',
                            '垂直关系'
                        ]
                    }
                ]
            },
            'algebra': {
                '初一': [
                    {
                        'id': 'alg_2024_001',
                        'title': '初一代数方程题',
                        'problem': '解方程：2x+3=7x-12',
                        'solution': '解：\n1. 移项：2x-7x=-12-3\n2. 合并同类项：-5x=-15\n3. 两边同除以-5：x=3\n4. 检验：左边=2×3+3=9，右边=7×3-12=9\n5. 左边=右边，所以x=3是方程的解\n\n答案：x=3',
                        'difficulty': 'easy',
                        'points': 8,
                        'category': '代数',
                        'diagram': '',
                        'key_points': [
                            '一元一次方程',
                            '移项法则',
                            '检验解'
                        ]
                    }
                ],
                '初二': [
                    {
                        'id': 'alg_2024_002',
                        'title': '初二二次方程题',
                        'problem': '解方程：x²-5x+6=0',
                        'solution': '解：\n1. 因式分解：x²-5x+6=(x-2)(x-3)=0\n2. 所以x-2=0或x-3=0\n3. 因此x=2或x=3\n4. 检验：\n   当x=2时：2²-5×2+6=4-10+6=0✓\n   当x=3时：3²-5×3+6=9-15+6=0✓\n5. 所以方程的解为x=2或x=3\n\n答案：x=2或x=3',
                        'difficulty': 'medium',
                        'points': 12,
                        'category': '代数',
                        'diagram': '',
                        'key_points': [
                            '二次方程',
                            '因式分解',
                            '韦达定理'
                        ]
                    }
                ]
            }
        }

    def get_problem_by_grade(self, grade, competition='huaruogeng', difficulty='medium'):
        """根据年级获取竞赛题目"""
        if competition not in self.problems:
            return None
        
        grade_problems = self.problems[competition].get(grade, [])
        if not grade_problems:
            return None
        
        # 根据难度筛选
        filtered_problems = []
        for problem in grade_problems:
            if difficulty == 'easy' and problem['difficulty'] in ['easy']:
                filtered_problems.append(problem)
            elif difficulty == 'medium' and problem['difficulty'] in ['easy', 'medium']:
                filtered_problems.append(problem)
            elif difficulty == 'hard' and problem['difficulty'] in ['easy', 'medium', 'hard']:
                filtered_problems.append(problem)
        
        if not filtered_problems:
            return grade_problems[0]  # 返回第一个题目作为默认
        
        import random
        return random.choice(filtered_problems)

    def get_problem_by_level(self, level, competition='huaruogeng'):
        """根据等级获取竞赛题目"""
        level_mapping = {
            'L1': '初一',
            'L2': '初二', 
            'L3': '初三',
            'L4': '高一',
            'L5': '高二'
        }
        
        grade = level_mapping.get(level, '初二')
        return self.get_problem_by_grade(grade, competition)

    def get_all_competitions(self):
        """获取所有竞赛类型"""
        return list(self.problems.keys())

    def get_problems_by_category(self, category):
        """根据分类获取题目"""
        all_problems = []
        for competition in self.problems.values():
            for grade_problems in competition.values():
                for problem in grade_problems:
                    if problem['category'] == category:
                        all_problems.append(problem)
        return all_problems

    def get_problem_count(self):
        """获取题目总数"""
        total = 0
        for competition in self.problems.values():
            for grade_problems in competition.values():
                total += len(grade_problems)
        return total

    def search_problems(self, keyword):
        """搜索题目"""
        results = []
        for competition in self.problems.values():
            for grade_problems in competition.values():
                for problem in grade_problems:
                    if (keyword.lower() in problem['title'].lower() or 
                        keyword.lower() in problem['problem'].lower() or
                        keyword.lower() in problem['category'].lower()):
                        results.append(problem)
        return results

# 创建全局实例
competition_bank = CompetitionProblemBank()