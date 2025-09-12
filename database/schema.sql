-- AI自习室软件数据库设计
-- 支持MySQL/PostgreSQL

-- 用户表
CREATE TABLE users (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    age INT,
    grade VARCHAR(20),
    school_name VARCHAR(100),
    school_type ENUM('primary', 'middle', 'high', 'other') DEFAULT 'primary',
    phone VARCHAR(20),
    avatar_url VARCHAR(255),
    target_level VARCHAR(50),
    current_level VARCHAR(10) DEFAULT 'L1',
    grade_level ENUM('L1', 'L2', 'L3', 'L4', 'L5') DEFAULT 'L1',
    join_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME,
    total_study_time DECIMAL(10,2) DEFAULT 0,
    completed_questions INT DEFAULT 0,
    average_accuracy DECIMAL(5,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 用户学习偏好表
CREATE TABLE user_preferences (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    subjects JSON,
    learning_style VARCHAR(50),
    daily_goal_questions INT DEFAULT 20,
    daily_goal_time INT DEFAULT 60,
    preferred_difficulty VARCHAR(20) DEFAULT 'medium',
    notification_settings JSON,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 学科表
CREATE TABLE subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    description TEXT,
    icon_url VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 知识点表
CREATE TABLE knowledge_points (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_id INT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    level INT DEFAULT 1,
    parent_id INT,
    prerequisite_ids JSON,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id),
    FOREIGN KEY (parent_id) REFERENCES knowledge_points(id)
);

-- 题目表
CREATE TABLE questions (
    id VARCHAR(50) PRIMARY KEY,
    subject_id INT,
    knowledge_point_ids JSON,
    question_text TEXT NOT NULL,
    question_type ENUM('single_choice', 'multiple_choice', 'fill_blank', 'essay') DEFAULT 'single_choice',
    options JSON,
    correct_answer TEXT NOT NULL,
    explanation TEXT,
    difficulty ENUM('easy', 'medium', 'hard', 'expert') DEFAULT 'medium',
    estimated_time INT DEFAULT 3,
    source VARCHAR(100),
    tags JSON,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);

-- 水平测试表
CREATE TABLE assessments (
    id VARCHAR(50) PRIMARY KEY,
    user_id VARCHAR(50),
    subject_id INT,
    assessment_type ENUM('initial', 'progress', 'final') DEFAULT 'initial',
    total_questions INT,
    correct_answers INT,
    score DECIMAL(5,2),
    level_achieved VARCHAR(10),
    time_spent INT,
    started_at DATETIME,
    completed_at DATETIME,
    status ENUM('in_progress', 'completed', 'abandoned') DEFAULT 'in_progress',
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);

-- 测试答案表
CREATE TABLE assessment_answers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    assessment_id VARCHAR(50),
    question_id VARCHAR(50),
    user_answer TEXT,
    is_correct BOOLEAN,
    time_spent INT,
    answered_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (assessment_id) REFERENCES assessments(id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(id)
);

-- 学习计划表
CREATE TABLE learning_plans (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    plan_name VARCHAR(100),
    target_level VARCHAR(10),
    duration_days INT,
    daily_questions INT,
    daily_time_minutes INT,
    focus_subjects JSON,
    milestones JSON,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 学习记录表
CREATE TABLE learning_sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    session_type ENUM('study', 'test', 'review') DEFAULT 'study',
    subject_id INT,
    questions_attempted INT DEFAULT 0,
    questions_correct INT DEFAULT 0,
    time_spent INT DEFAULT 0,
    accuracy DECIMAL(5,2) DEFAULT 0,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    ended_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);

-- 答题记录表
CREATE TABLE question_attempts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    question_id VARCHAR(50),
    session_id INT,
    user_answer TEXT,
    is_correct BOOLEAN,
    time_spent INT,
    difficulty_rating INT,
    attempted_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (question_id) REFERENCES questions(id),
    FOREIGN KEY (session_id) REFERENCES learning_sessions(id)
);

-- 学习进度表
CREATE TABLE learning_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    subject_id INT,
    knowledge_point_id INT,
    mastery_level DECIMAL(5,2) DEFAULT 0,
    questions_attempted INT DEFAULT 0,
    questions_correct INT DEFAULT 0,
    last_practiced DATETIME,
    next_review DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (subject_id) REFERENCES subjects(id),
    FOREIGN KEY (knowledge_point_id) REFERENCES knowledge_points(id),
    UNIQUE KEY unique_user_knowledge (user_id, knowledge_point_id)
);

-- 记忆训练表
CREATE TABLE memory_training (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    training_type ENUM('spaced_repetition', 'memory_palace', 'association') DEFAULT 'spaced_repetition',
    content_id VARCHAR(50),
    content_type VARCHAR(50),
    difficulty_level INT DEFAULT 1,
    success_count INT DEFAULT 0,
    failure_count INT DEFAULT 0,
    next_review DATETIME,
    interval_days INT DEFAULT 1,
    ease_factor DECIMAL(3,2) DEFAULT 2.5,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 竞赛信息表
CREATE TABLE competitions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    subject_id INT,
    level VARCHAR(50),
    description TEXT,
    registration_start DATETIME,
    registration_end DATETIME,
    competition_date DATETIME,
    max_participants INT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);

-- 用户竞赛记录表
CREATE TABLE user_competitions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    competition_id INT,
    registration_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    score DECIMAL(5,2),
    rank INT,
    certificate_url VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (competition_id) REFERENCES competitions(id)
);

-- 学习成就表
CREATE TABLE achievements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    icon_url VARCHAR(255),
    criteria JSON,
    points INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 用户成就表
CREATE TABLE user_achievements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    achievement_id INT,
    earned_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (achievement_id) REFERENCES achievements(id),
    UNIQUE KEY unique_user_achievement (user_id, achievement_id)
);

-- 学习统计表（用于快速查询）
CREATE TABLE learning_stats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    stat_date DATE,
    questions_attempted INT DEFAULT 0,
    questions_correct INT DEFAULT 0,
    study_time_minutes INT DEFAULT 0,
    accuracy DECIMAL(5,2) DEFAULT 0,
    level_progress DECIMAL(5,2) DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id),
    UNIQUE KEY unique_user_date (user_id, stat_date)
);

-- AI导师对话表
CREATE TABLE ai_conversations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    conversation_id VARCHAR(100) UNIQUE,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_message_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_messages INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- AI导师消息表
CREATE TABLE ai_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    conversation_id VARCHAR(100),
    user_id VARCHAR(50),
    message_type ENUM('user', 'ai') NOT NULL,
    message_content TEXT NOT NULL,
    intent VARCHAR(50),
    confidence DECIMAL(3,2),
    keywords JSON,
    response_time_ms INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id) REFERENCES ai_conversations(conversation_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- AI推荐内容表
CREATE TABLE ai_recommendations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    conversation_id VARCHAR(100),
    recommendation_type ENUM('question', 'video', 'test', 'book', 'plan', 'resource') NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    subject VARCHAR(50),
    difficulty VARCHAR(20),
    url VARCHAR(500),
    is_viewed BOOLEAN DEFAULT FALSE,
    viewed_at DATETIME,
    is_helpful BOOLEAN,
    feedback_rating INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (conversation_id) REFERENCES ai_conversations(conversation_id) ON DELETE CASCADE
);

-- AI学习建议表
CREATE TABLE ai_suggestions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    conversation_id VARCHAR(100),
    suggestion_type VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    action VARCHAR(100),
    description TEXT,
    is_followed BOOLEAN DEFAULT FALSE,
    followed_at DATETIME,
    effectiveness_rating INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (conversation_id) REFERENCES ai_conversations(conversation_id) ON DELETE CASCADE
);

-- AI导师知识库表
CREATE TABLE ai_knowledge_base (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    subcategory VARCHAR(50),
    level VARCHAR(10),
    subject VARCHAR(50),
    content_type ENUM('topic', 'resource', 'template', 'keyword') NOT NULL,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    metadata JSON,
    usage_count INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- AI导师意图分析表
CREATE TABLE ai_intent_analysis (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50),
    message_hash VARCHAR(64),
    detected_intent VARCHAR(50) NOT NULL,
    confidence DECIMAL(3,2) NOT NULL,
    keywords JSON,
    user_level VARCHAR(10),
    user_grade VARCHAR(20),
    response_time_ms INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_message_hash (message_hash),
    INDEX idx_intent (detected_intent)
);

-- 创建索引以提高查询性能
CREATE INDEX idx_users_level ON users(current_level);
CREATE INDEX idx_users_join_date ON users(join_date);
CREATE INDEX idx_questions_subject ON questions(subject_id);
CREATE INDEX idx_questions_difficulty ON questions(difficulty);
CREATE INDEX idx_questions_active ON questions(is_active);
CREATE INDEX idx_assessments_user ON assessments(user_id);
CREATE INDEX idx_assessments_subject ON assessments(subject_id);
CREATE INDEX idx_learning_sessions_user ON learning_sessions(user_id);
CREATE INDEX idx_learning_sessions_date ON learning_sessions(started_at);
CREATE INDEX idx_question_attempts_user ON question_attempts(user_id);
CREATE INDEX idx_question_attempts_question ON question_attempts(question_id);
CREATE INDEX idx_learning_progress_user ON learning_progress(user_id);
CREATE INDEX idx_memory_training_user ON memory_training(user_id);
CREATE INDEX idx_memory_training_review ON memory_training(next_review);

-- 插入示例数据
-- 年级配置表
CREATE TABLE grade_configs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    grade_name VARCHAR(50) NOT NULL,
    age_min INT,
    age_max INT,
    school_type ENUM('primary', 'middle', 'high') NOT NULL,
    level_mapping ENUM('L1', 'L2', 'L3', 'L4', 'L5') NOT NULL,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 年龄水平映射表
CREATE TABLE age_level_mapping (
    id INT AUTO_INCREMENT PRIMARY KEY,
    age_min INT NOT NULL,
    age_max INT NOT NULL,
    grade_level ENUM('L1', 'L2', 'L3', 'L4', 'L5') NOT NULL,
    description VARCHAR(100),
    learning_focus TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO subjects (name, description, icon_url) VALUES
('数学', '数学学科，包括代数、几何、微积分等', '/icons/math.png'),
('物理', '物理学科，包括力学、电学、光学等', '/icons/physics.png'),
('化学', '化学学科，包括有机化学、无机化学等', '/icons/chemistry.png'),
('生物', '生物学科，包括细胞生物学、遗传学等', '/icons/biology.png'),
('语文', '语文学科，包括阅读、写作、文言文等', '/icons/chinese.png'),
('英语', '英语学科，包括语法、词汇、阅读等', '/icons/english.png'),
('科学', '科学学科，包括自然常识、基础实验等', '/icons/science.png');

-- 插入年级配置数据
INSERT INTO grade_configs (grade_name, age_min, age_max, school_type, level_mapping, description) VALUES
('小学三年级', 8, 9, 'primary', 'L1', '基础运算、简单几何'),
('小学四年级', 9, 10, 'primary', 'L1', '分数小数、面积体积'),
('小学五年级', 10, 11, 'primary', 'L2', '代数基础、应用题'),
('小学六年级', 11, 12, 'primary', 'L2', '比例百分数、立体几何'),
('初中一年级', 12, 13, 'middle', 'L3', '代数、几何、物理入门'),
('初中二年级', 13, 14, 'middle', 'L3', '函数、力学、化学基础'),
('初中三年级', 14, 15, 'middle', 'L4', '综合应用、中考冲刺'),
('高中一年级', 15, 16, 'high', 'L4', '高等数学、竞赛入门'),
('高中二年级', 16, 17, 'high', 'L4', '深度理解、竞赛提升'),
('高中三年级', 17, 18, 'high', 'L5', '全国竞赛、高考冲刺');

-- 插入年龄水平映射数据
INSERT INTO age_level_mapping (age_min, age_max, grade_level, description, learning_focus) VALUES
(8, 9, 'L1', '小学低年级', '基础运算、简单几何、学习兴趣培养'),
(10, 11, 'L2', '小学高年级', '分数小数、应用题、逻辑思维'),
(12, 13, 'L3', '初中低年级', '代数几何、物理入门、学习方法'),
(14, 15, 'L4', '初中高年级', '函数应用、化学基础、竞赛入门'),
(16, 18, 'L5', '高中阶段', '高等数学、竞赛技巧、全国竞赛');

INSERT INTO knowledge_points (subject_id, name, description, level) VALUES
(1, '基础运算', '加减乘除基本运算', 1),
(1, '代数', '代数表达式和方程', 2),
(1, '几何', '平面几何和立体几何', 2),
(1, '函数', '函数概念和性质', 3),
(1, '微积分', '导数和积分', 4),
(2, '力学', '牛顿定律和运动学', 2),
(2, '电学', '电场和电路', 3),
(2, '光学', '光的性质和现象', 3);

INSERT INTO achievements (name, description, criteria, points) VALUES
('初学者', '完成第一个学习任务', '{"completed_questions": 1}', 10),
('勤奋学习者', '连续学习7天', '{"consecutive_days": 7}', 50),
('题目达人', '完成100道题目', '{"completed_questions": 100}', 100),
('准确射手', '连续答对20道题目', '{"consecutive_correct": 20}', 75),
('时间管理大师', '单次学习超过2小时', '{"single_session_time": 120}', 30),
('竞赛选手', '达到L5水平', '{"level": "L5"}', 200);
