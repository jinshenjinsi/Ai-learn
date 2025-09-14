-- AI自习室完整数据库设计
-- 基于ChatGPT提供的专业方案

-- 1. 教材课程表
CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject VARCHAR(50) NOT NULL,           -- 学科（语文/数学/英语/物理/化学/生物）
    grade VARCHAR(20) NOT NULL,             -- 年级（初中一年级/高中二年级等）
    grade_level VARCHAR(10) NOT NULL,       -- 等级（L1-L5）
    chapter VARCHAR(100) NOT NULL,          -- 章节
    section VARCHAR(100),                   -- 小节
    title VARCHAR(200) NOT NULL,            -- 课程标题
    content TEXT,                           -- 课程内容（HTML/文本）
    knowledge_points TEXT,                  -- 知识点（JSON格式）
    resources TEXT,                         -- 资源链接（视频/图片/表格等）
    difficulty VARCHAR(20) DEFAULT 'medium', -- 难度（easy/medium/hard）
    duration INTEGER DEFAULT 0,             -- 预计学习时间（分钟）
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. 老师视频课程表
CREATE TABLE video_courses (
    video_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,                      -- 关联教材课程
    title VARCHAR(200) NOT NULL,            -- 视频标题
    video_url VARCHAR(500),                 -- 视频文件路径
    video_type VARCHAR(20) DEFAULT 'mp4',   -- 视频格式
    ppt_url VARCHAR(500),                   -- PPT文件路径
    duration INTEGER,                       -- 视频时长（秒）
    teacher_name VARCHAR(100),              -- 教师姓名
    teacher_info TEXT,                      -- 教师信息
    description TEXT,                       -- 视频描述
    thumbnail_url VARCHAR(500),             -- 缩略图
    view_count INTEGER DEFAULT 0,           -- 观看次数
    rating DECIMAL(3,2) DEFAULT 0,          -- 评分
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

-- 3. 题库表（竞赛试卷、练习题）
CREATE TABLE questions (
    question_id VARCHAR(50) PRIMARY KEY,    -- 题目唯一ID
    subject VARCHAR(50) NOT NULL,           -- 学科
    grade VARCHAR(20) NOT NULL,             -- 年级
    grade_level VARCHAR(10) NOT NULL,       -- 等级
    source VARCHAR(100),                    -- 来源（省赛/全国/辅导书/课本）
    exam_year INTEGER,                      -- 考试年份
    exam_type VARCHAR(50),                  -- 考试类型（期中/期末/竞赛/模拟）
    chapter VARCHAR(100),                   -- 章节
    knowledge_point VARCHAR(100),           -- 知识点
    question_type VARCHAR(20),              -- 题型（选择题/填空题/解答题/计算题）
    content TEXT NOT NULL,                  -- 题目内容
    options TEXT,                           -- 选择题选项（JSON格式）
    answer TEXT NOT NULL,                   -- 正确答案
    difficulty VARCHAR(20) DEFAULT 'medium', -- 难度
    score INTEGER DEFAULT 1,                -- 分值
    estimated_time INTEGER DEFAULT 5,       -- 预计答题时间（分钟）
    hint TEXT,                              -- 提示
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. 解题解析表
CREATE TABLE solutions (
    solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id VARCHAR(50) NOT NULL,       -- 关联题目ID
    knowledge_points TEXT,                  -- 涉及知识点（JSON格式）
    step_by_step_solution TEXT NOT NULL,    -- 分步解析
    key_concepts TEXT,                      -- 关键概念
    common_mistakes TEXT,                   -- 常见错误
    tips TEXT,                              -- 解题技巧
    related_questions TEXT,                 -- 相关题目ID（JSON格式）
    video_url VARCHAR(500),                 -- 视频解析链接
    ai_generated BOOLEAN DEFAULT 0,         -- 是否AI生成
    rating DECIMAL(3,2) DEFAULT 0,          -- 解析质量评分
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (question_id) REFERENCES questions(question_id)
);

-- 5. 知识点表
CREATE TABLE knowledge_points (
    point_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject VARCHAR(50) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    grade_level VARCHAR(10) NOT NULL,
    point_name VARCHAR(100) NOT NULL,
    description TEXT,
    parent_id INTEGER,                      -- 父级知识点
    difficulty_level INTEGER DEFAULT 1,    -- 难度等级1-5
    prerequisites TEXT,                     -- 前置知识点（JSON格式）
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (parent_id) REFERENCES knowledge_points(point_id)
);

-- 6. 学习资源表
CREATE TABLE learning_resources (
    resource_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,
    question_id VARCHAR(50),
    resource_type VARCHAR(20),              -- 类型（video/image/pdf/audio）
    resource_url VARCHAR(500),
    resource_name VARCHAR(200),
    description TEXT,
    file_size INTEGER,                      -- 文件大小（字节）
    duration INTEGER,                       -- 时长（秒，仅音视频）
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES courses(course_id),
    FOREIGN KEY (question_id) REFERENCES questions(question_id)
);

-- 7. 用户学习记录表（扩展原有表）
CREATE TABLE user_study_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    course_id INTEGER,
    question_id VARCHAR(50),
    study_type VARCHAR(20),                 -- 学习类型（course/question/video）
    progress_percent REAL DEFAULT 0,        -- 学习进度
    time_spent INTEGER DEFAULT 0,           -- 学习时间（秒）
    score REAL,                             -- 得分（仅题目）
    is_completed BOOLEAN DEFAULT 0,         -- 是否完成
    notes TEXT,                             -- 学习笔记
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id),
    FOREIGN KEY (question_id) REFERENCES questions(question_id)
);

-- 创建索引
CREATE INDEX idx_courses_subject_grade ON courses(subject, grade);
CREATE INDEX idx_courses_chapter ON courses(chapter);
CREATE INDEX idx_questions_subject_grade ON questions(subject, grade);
CREATE INDEX idx_questions_difficulty ON questions(difficulty);
CREATE INDEX idx_questions_knowledge_point ON questions(knowledge_point);
CREATE INDEX idx_solutions_question_id ON solutions(question_id);
CREATE INDEX idx_knowledge_points_subject_grade ON knowledge_points(subject, grade);
CREATE INDEX idx_user_study_records_user_id ON user_study_records(user_id);

