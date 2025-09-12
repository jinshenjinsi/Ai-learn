"""
数学竞赛题库 - 华罗庚杯、希望杯等
"""

class CompetitionProblemBank:
    def __init__(self):
        self.problems = {
            'huaruogeng': {
                'level_1': [
                    {
                        'id': 'hg_001',
                        'title': '等腰三角形与圆',
                        'difficulty': '华罗庚杯初赛',
                        'grade': '初二',
                        'problem': '''在△ABC中，AB = AC = 5，BC = 6。以BC为直径作圆O，圆O与AB、AC分别交于点D、E（D、E不同于A）。连接DE。
求：(1) DE的长度；(2) △ADE的面积；(3) 证明DE是圆O的切线。''',
                        'diagram': '''
        A
       /|\\
      / | \\
     /  |  \\
    /   |   \\
   /    |    \\
  /     |     \\
 /      |      \\
/_______|_______\\
B       O       C
 \\      |      /
  \\     |     /
   \\    |    /
    \\   |   /
     \\  |  /
      \\ | /
       \\|/
        D
''',
                        'solution': '''解：(1) 因为BC是直径，所以∠BDC = 90°。
在等腰△ABC中，作高AH，则H是BC中点，BH = 3。
由勾股定理：AH = √(AB² - BH²) = √(25 - 9) = 4。
设BD = x，则DC = 6-x。
由射影定理：BD² = BH·BC = 3×6 = 18，所以BD = 3√2。
同理：DC = 3√2。
在△BDE中，由勾股定理：DE = √(BD² + BE²) = √(18 + 9) = 3√3。

(2) △ADE的面积 = (1/2)×AD×AE×sin∠DAE = (1/2)×2×2×sin60° = √3。

(3) 因为∠BDE = ∠BCE = 90°，所以DE⊥BC，即DE是圆O的切线。''',
                        'key_points': ['等腰三角形性质', '圆的性质', '勾股定理', '射影定理', '切线判定']
                    }
                ],
                'level_2': [
                    {
                        'id': 'hg_002',
                        'title': '四边形与圆',
                        'difficulty': '华罗庚杯复赛',
                        'grade': '初二',
                        'problem': '''在四边形ABCD中，AB = BC = CD = DA = 2，∠A = 60°。以AC为直径作圆O，圆O与BD交于点E、F。
求：EF的长度。''',
                        'diagram': '''
    A
   / \\
  /   \\
 /     \\
D-------C
 \\     /
  \\   /
   \\ /
    B
''',
                        'solution': '''解：因为ABCD是菱形，所以AC⊥BD。
设AC与BD交于点O，则O是AC中点。
由菱形性质：AC = 2√3，BD = 2。
因为AC是直径，所以∠AEC = ∠AFC = 90°。
由射影定理：OE² = AE·EC = 1×2 = 2，所以OE = √2。
同理：OF = √2。
所以：EF = OE + OF = 2√2。''',
                        'key_points': ['菱形性质', '圆的性质', '射影定理']
                    }
                ]
            },
            'xiwangbei': [
                {
                    'id': 'xw_001',
                    'title': '三角形面积问题',
                    'difficulty': '希望杯',
                    'grade': '初二',
                    'problem': '''在△ABC中，AB = 3，AC = 4，BC = 5。点D在BC上，且BD = 2。过D作DE∥AB交AC于E，过D作DF∥AC交AB于F。
求：四边形AEDF的面积。''',
                    'diagram': '''
    A
   / \\
  /   \\
 /     \\
F-------E
 \\     /
  \\   /
   \\ /
    D
   / \\
  /   \\
 /     \\
B-------C
''',
                    'solution': '''解：因为AB = 3，AC = 4，BC = 5，所以△ABC是直角三角形。
由DE∥AB，得：CE/CA = CD/CB = 3/5，所以CE = 12/5。
由DF∥AC，得：BF/BA = BD/BC = 2/5，所以BF = 6/5。
四边形AEDF的面积 = △ABC面积 - △CDE面积 - △BDF面积
= 6 - (1/2)×(12/5)×(9/5) - (1/2)×(6/5)×(8/5)
= 6 - 54/25 - 24/25 = 6 - 78/25 = 72/25。''',
                    'key_points': ['相似三角形', '面积计算', '平行线性质']
                }
            ]
        }
    
    def get_problem_by_level(self, level, competition='huaruogeng'):
        """根据水平获取题目"""
        if competition in self.problems:
            if level in self.problems[competition]:
                import random
                return random.choice(self.problems[competition][level])
        return None
    
    def get_problem_by_grade(self, grade, difficulty='medium'):
        """根据年级获取题目"""
        all_problems = []
        for comp in self.problems.values():
            if isinstance(comp, dict):
                for level_problems in comp.values():
                    all_problems.extend(level_problems)
            else:
                all_problems.extend(comp)
        
        # 筛选年级和难度
        filtered = [p for p in all_problems if p['grade'] == grade]
        if filtered:
            import random
            return random.choice(filtered)
        return None
    
    def search_problems(self, keywords):
        """搜索题目"""
        results = []
        for comp in self.problems.values():
            if isinstance(comp, dict):
                for level_problems in comp.values():
                    for problem in level_problems:
                        if any(keyword in problem['title'] or keyword in problem['problem'] 
                               for keyword in keywords):
                            results.append(problem)
            else:
                for problem in comp:
                    if any(keyword in problem['title'] or keyword in problem['problem'] 
                           for keyword in keywords):
                        results.append(problem)
        return results
