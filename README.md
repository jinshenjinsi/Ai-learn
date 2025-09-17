# AI自习室系统

一个基于AI的智能学习平台，提供个性化学习内容、智能导师对话和数字人交互功能。

## 项目结构

```
AI学习/
├── web/                    # 前端文件
│   ├── pages/             # HTML页面
│   │   ├── dashboard.html     # 主控制台
│   │   ├── ai-tutor.html      # AI导师对话
│   │   ├── topic-learning.html # 主题学习
│   │   └── ...               # 其他页面
│   └── assets/            # 静态资源
│       ├── css/           # 样式文件
│       ├── js/            # JavaScript文件
│       ├── images/        # 图片资源
│       └── videos/        # 视频资源
├── backend/               # 后端文件
│   ├── api/              # API接口
│   │   ├── learning_api.py    # 学习内容API
│   │   ├── user_api.py        # 用户管理API
│   │   └── ...               # 其他API
│   ├── scripts/          # 数据脚本
│   │   ├── seed_*.py         # 数据填充脚本
│   │   └── ...               # 其他脚本
│   └── data/             # 数据文件
│       ├── enhanced_ai_study.db  # 主数据库
│       ├── users.db             # 用户数据库
│       └── ...                  # 其他数据文件
├── docs/                 # 文档
├── tests/                # 测试文件
└── README.md            # 项目说明
```

## 功能特性

### 🎯 核心功能
- **智能学习系统**: 基于AI的个性化学习内容推荐
- **AI导师对话**: 智能问答和学术指导
- **数字人交互**: 沉浸式学习体验
- **多学科支持**: 数学、物理、化学、生物、语文、英语
- **难度分级**: 简单、中等、困难三个难度级别

### 📚 学习内容
- **八年级上学期**: 数学、物理、化学、生物、语文、英语
- **八年级下学期**: 数学、物理、化学、生物、语文、英语
- **丰富题库**: 每学科每章节包含多样化练习题
- **智能解析**: 详细的解题步骤和知识点说明

### 🔧 技术特性
- **前后端分离**: HTML + JavaScript + Python Flask
- **数据库**: SQLite 轻量级数据库
- **响应式设计**: 适配各种设备屏幕
- **模块化架构**: 易于维护和扩展

## 快速开始

### 环境要求
- Python 3.8+
- 现代浏览器 (Chrome, Firefox, Safari, Edge)

### 安装步骤

1. **克隆项目**
   ```bash
   git clone https://github.com/jinshenjinsi/Ai-learn.git
   cd Ai-learn
   ```

2. **安装依赖**
   ```bash
   pip install flask flask-cors sqlite3
   ```

3. **启动服务**
   ```bash
   # 启动后端服务
   python backend/api/learning_api.py
   
   # 启动前端服务 (新终端)
   python start_frontend.py
   ```

4. **访问系统**
   - 打开浏览器访问: http://localhost:8000
   - 默认管理员账号: admin / admin123

### 一键启动
```bash
python start_services.py
```

## 使用指南

### 用户注册登录
1. 访问登录页面
2. 注册新账号或使用现有账号登录
3. 系统会自动跳转到主控制台

### 开始学习
1. 在主控制台选择学科
2. 选择具体章节
3. 开始练习或观看视频
4. 与AI导师对话获取帮助

### 管理员功能
- 用户管理
- 内容管理
- 系统监控

## API接口

### 学习内容API
- `GET /api/learning/plans` - 获取学习计划
- `GET /api/learning/lessons` - 获取课程列表
- `GET /api/learning/exercises/chapter` - 获取章节练习
- `GET /api/learning/exercises/lesson` - 获取课程练习

### 用户管理API
- `POST /api/users/register` - 用户注册
- `POST /api/users/login` - 用户登录
- `GET /api/users/profile` - 获取用户信息
- `PUT /api/users/profile` - 更新用户信息

## 开发说明

### 数据库结构
- `questions`: 题目表
- `solutions`: 解答表
- `users`: 用户表
- `learning_plans`: 学习计划表

### 数据填充
```bash
# 填充八年级上学期数据
python backend/scripts/seed_eighth_grade_core.py

# 填充八年级下学期数据
python backend/scripts/seed_baxia_*.py
```

### 自定义配置
- 修改 `backend/api/learning_api.py` 中的端口配置
- 修改 `start_frontend.py` 中的前端端口配置

## 版本历史

- **v2.1** - 数字人立体跳出效果
- **v1.3.0** - 数据获取与导入系统完善版
- **v1.2.0** - AI自习室系统完善版
- **v1.0** - 基础功能版本

## 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 发起 Pull Request

## 许可证

本项目采用 MIT 许可证。

## 联系方式

- 项目地址: https://github.com/jinshenjinsi/Ai-learn
- 问题反馈: 请在 GitHub Issues 中提交

---

**AI自习室系统** - 让学习更智能，让教育更高效！
