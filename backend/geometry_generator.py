"""
几何题目生成器
生成八年级几何题目和ASCII图形
"""

class GeometryGenerator:
    def __init__(self):
        self.geometry_templates = {
            'triangle': {
                'equilateral': {
                    'description': '等边三角形',
                    'ascii': '''
    /\\
   /  \\
  /____\\
''',
                    'properties': '三条边相等，三个角都是60°'
                },
                'right': {
                    'description': '直角三角形',
                    'ascii': '''
    |
    |
    |____
''',
                    'properties': '有一个90°角，满足勾股定理'
                },
                'isosceles': {
                    'description': '等腰三角形',
                    'ascii': '''
    /\\
   /  \\
  /____\\
''',
                    'properties': '两条边相等，两个底角相等'
                }
            },
            'quadrilateral': {
                'square': {
                    'description': '正方形',
                    'ascii': '''
┌─────┐
│     │
│     │
└─────┘
''',
                    'properties': '四条边相等，四个角都是90°'
                },
                'rectangle': {
                    'description': '长方形',
                    'ascii': '''
┌─────────┐
│         │
│         │
└─────────┘
''',
                    'properties': '对边相等，四个角都是90°'
                },
                'parallelogram': {
                    'description': '平行四边形',
                    'ascii': '''
    ┌─────┐
   ╱     ╱
  ╱     ╱
 ╱_____╱
''',
                    'properties': '对边平行且相等，对角相等'
                },
                'trapezoid': {
                    'description': '梯形',
                    'ascii': '''
    ┌─────┐
   ╱       ╲
  ╱         ╲
 ╱___________╲
''',
                    'properties': '一组对边平行'
                }
            },
            'circle': {
                'description': '圆形',
                'ascii': '''
    ╭─────╮
   ╱       ╲
  ╱    ●    ╲
 ╱           ╲
╱_____________╲
''',
                'properties': '所有点到圆心距离相等'
            }
        }
    
    def generate_geometry_problem(self, grade_level: str, topic: str = None) -> dict:
        """生成几何题目"""
        if grade_level in ['L3', 'L4']:  # 初中水平
            return self.generate_middle_school_problem(topic)
        else:
            return self.generate_elementary_problem(topic)
    
    def generate_middle_school_problem(self, topic: str = None) -> dict:
        """生成初中几何题目"""
        problems = [
            {
                'title': '三角形内角和定理',
                'question': '在△ABC中，∠A = 60°，∠B = 80°，求∠C的度数。',
                'diagram': self.geometry_templates['triangle']['equilateral']['ascii'],
                'solution': '根据三角形内角和定理，∠A + ∠B + ∠C = 180°\n所以 ∠C = 180° - 60° - 80° = 40°',
                'difficulty': 'easy'
            },
            {
                'title': '勾股定理应用',
                'question': '在直角三角形ABC中，∠C = 90°，AC = 3，BC = 4，求AB的长度。',
                'diagram': self.geometry_templates['triangle']['right']['ascii'],
                'solution': '根据勾股定理：AB² = AC² + BC² = 3² + 4² = 9 + 16 = 25\n所以 AB = √25 = 5',
                'difficulty': 'medium'
            },
            {
                'title': '平行四边形性质',
                'question': '在平行四边形ABCD中，AB = 6cm，BC = 8cm，∠A = 60°，求平行四边形的面积。',
                'diagram': self.geometry_templates['quadrilateral']['parallelogram']['ascii'],
                'solution': '平行四边形的面积 = 底 × 高\n需要先求高：h = AB × sin(60°) = 6 × √3/2 = 3√3\n面积 = BC × h = 8 × 3√3 = 24√3 cm²',
                'difficulty': 'hard'
            },
            {
                'title': '圆的周长和面积',
                'question': '一个圆的半径是5cm，求这个圆的周长和面积。',
                'diagram': self.geometry_templates['circle']['ascii'],
                'solution': '周长 C = 2πr = 2 × π × 5 = 10π cm\n面积 S = πr² = π × 5² = 25π cm²',
                'difficulty': 'medium'
            },
            {
                'title': '相似三角形',
                'question': '在△ABC和△DEF中，∠A = ∠D，∠B = ∠E，AB = 6，DE = 9，BC = 8，求EF的长度。',
                'diagram': '''
△ABC:     △DEF:
  A         D
 ╱ ╲       ╱ ╲
B───C     E───F
''',
                'solution': '因为∠A = ∠D，∠B = ∠E，所以△ABC ∽ △DEF\n根据相似比：AB/DE = BC/EF\n6/9 = 8/EF，所以 EF = 8 × 9/6 = 12',
                'difficulty': 'hard'
            }
        ]
        
        if topic:
            # 根据主题筛选题目
            filtered_problems = [p for p in problems if topic in p['title'] or topic in p['question']]
            if filtered_problems:
                import random
                return random.choice(filtered_problems)
        
        import random
        return random.choice(problems)
    
    def generate_elementary_problem(self, topic: str = None) -> dict:
        """生成小学几何题目"""
        problems = [
            {
                'title': '认识图形',
                'question': '下面哪个图形是正方形？\nA) 长方形  B) 正方形  C) 三角形  D) 圆形',
                'diagram': self.geometry_templates['quadrilateral']['square']['ascii'],
                'solution': 'B) 正方形\n正方形有四条相等的边和四个直角',
                'difficulty': 'easy'
            },
            {
                'title': '计算周长',
                'question': '一个正方形的边长是4cm，它的周长是多少？',
                'diagram': self.geometry_templates['quadrilateral']['square']['ascii'],
                'solution': '正方形的周长 = 4 × 边长 = 4 × 4 = 16cm',
                'difficulty': 'easy'
            },
            {
                'title': '计算面积',
                'question': '一个长方形的长是6cm，宽是4cm，它的面积是多少？',
                'diagram': self.geometry_templates['quadrilateral']['rectangle']['ascii'],
                'solution': '长方形的面积 = 长 × 宽 = 6 × 4 = 24cm²',
                'difficulty': 'medium'
            }
        ]
        
        import random
        return random.choice(problems)
    
    def create_ascii_diagram(self, shape_type: str, shape_name: str) -> str:
        """创建ASCII图形"""
        if shape_type in self.geometry_templates:
            if shape_name in self.geometry_templates[shape_type]:
                return self.geometry_templates[shape_type][shape_name]['ascii']
        return "图形暂不可用"
    
    def get_geometry_help(self) -> str:
        """获取几何学习帮助"""
        return """
🔺 几何图形绘制指南：

1. 直角三角形：
```
   /|
  / |
 /  |
/___|
```

2. 等边三角形：
```
   /\\
  /  \\
 /____\\
```

3. 正方形：
```
┌─────┐
│     │
│     │
└─────┘
```

4. 长方形：
```
┌─────────┐
│         │
│         │
└─────────┘
```

5. 平行四边形：
```
    ┌─────┐
   ╱     ╱
  ╱     ╱
 ╱_____╱
```

6. 梯形：
```
    ┌─────┐
   ╱       ╲
  ╱         ╲
 ╱___________╲
```

7. 圆形：
```
    ╭─────╮
   ╱       ╲
  ╱    ●    ╲
 ╱           ╲
╱_____________╲
```

💡 学习建议：
- 自己动手画图有助于理解
- 标注已知条件
- 注意角度和长度的关系
- 多练习不同类型的题目
"""
    
    def get_shape_properties(self, shape_type: str, shape_name: str) -> str:
        """获取图形性质"""
        if shape_type in self.geometry_templates:
            if shape_name in self.geometry_templates[shape_type]:
                return self.geometry_templates[shape_type][shape_name]['properties']
        return "性质信息暂不可用"
