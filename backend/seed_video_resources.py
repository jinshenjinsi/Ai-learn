#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为部分重点课程挂接视频资源
"""

import sqlite3

DB = 'enhanced_ai_study.db'

VIDEOS = [
    # (course_id, title, url, duration, teacher, thumb)
]

# 将依据标题匹配添加视频
TARGETS = [
    ('L4', '数学', '1.1 二次根式的概念', '二次根式概念精讲', 'https://example.com/videos/math_l4_radical_intro.mp4', 600, '王老师', ''),
    ('L4', '数学', '2.1 配方法', '一元二次方程配方法', 'https://example.com/videos/math_l4_complete_square.mp4', 720, '李老师', ''),
    ('L4', '物理', '3.2 阿基米德原理', '阿基米德原理与浮力', 'https://example.com/videos/phys_l4_buoy.mp4', 540, '赵老师', '')
]

def main():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    added = 0
    for level, subject, lesson_title, vtitle, url, dur, teacher, thumb in TARGETS:
        cur.execute('''
            SELECT course_id FROM courses
            WHERE grade_level=? AND subject=? AND title=?
            LIMIT 1
        ''', (level, subject, lesson_title))
        row = cur.fetchone()
        if not row:
            continue
        course_id = row['course_id']
        cur.execute('''
            INSERT INTO video_courses (course_id, title, video_url, duration, teacher_name, teacher_info, description, thumbnail_url, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        ''', (course_id, vtitle, url, dur, teacher, '', vtitle, thumb))
        added += 1
    conn.commit()
    conn.close()
    print(f"✅ 视频资源新增 {added} 条")

if __name__ == '__main__':
    main()
