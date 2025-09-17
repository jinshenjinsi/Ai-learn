#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为生物、语文、英语学科补充真实题库：
- 生物：八年级上·第二章 遗传与变异
- 语文：八年级下·第二单元 古诗词鉴赏  
- 英语：Unit 1 Writing（重点写作）
"""
import sqlite3
import json
from typing import List, Dict, Tuple
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(os.path.join(__file__, '..')))
DB_PATH = os.path.join(PROJECT_ROOT, 'enhanced_ai_study.db')

LEVEL = 'L4'
GRADE = '初中二年级'

def ensure_tables(conn: sqlite3.Connection):
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS solutions (
        question_id VARCHAR(50) PRIMARY KEY,
        knowledge_points TEXT,
        step_by_step_solution TEXT,
        key_concepts TEXT,
        common_mistakes TEXT,
        tips TEXT,
        ai_generated INTEGER DEFAULT 1,
        rating INTEGER DEFAULT 0
    )
    ''')
    conn.commit()

def make_choice(options: List[str], answer_index: int) -> Tuple[str, str]:
    return json.dumps(options, ensure_ascii=False), ['A','B','C','D'][answer_index]

def insert_batch(conn: sqlite3.Connection, rows: List[Dict]):
    cur = conn.cursor()
    cur.executemany('''
        INSERT OR REPLACE INTO questions
        (question_id, subject, grade, grade_level, source, exam_year, exam_type, chapter, knowledge_point,
         question_type, content, options, answer, difficulty, score, estimated_time, hint, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', [(
        r['question_id'], r['subject'], GRADE, LEVEL, '教材同步题库', None, None, r['chapter'], r['kp'],
        r['qtype'], r['content'], r['options'], r['answer'], r['difficulty'], r['score'], r['etime'], r.get('hint')
    ) for r in rows])

    cur.executemany('''
        INSERT OR REPLACE INTO solutions
        (question_id, knowledge_points, step_by_step_solution, key_concepts, common_mistakes, tips, ai_generated, rating)
        VALUES (?, ?, ?, ?, ?, ?, 1, 0)
    ''', [(
        r['question_id'], json.dumps([r['kp']], ensure_ascii=False), r['steps'], r['keys'], r['mistakes'], r['tips']
    ) for r in rows])
    conn.commit()

def build_biology_genetics():
    chapter = '八年级上·第二章 遗传与变异'
    subject = '生物'
    rows = []
    # easy 10题：不同概念判断
    easy_q = [
        ('下列哪项是遗传物质？', ['DNA','蛋白质','糖类','脂类'], 0),
        ('下列哪项在细胞分裂中负责遗传信息传递？', ['染色体','细胞膜','液泡','线粒体'], 0),
        ('人类体细胞的染色体数目通常为？', ['46条','23条','48条','44条'], 0),
        ('孟德尔遗传定律首先研究的材料是？', ['豌豆','玉米','水稻','小麦'], 0),
        ('显性性状的表现需要基因型是？', ['AA或Aa','aa','Aa或aa','仅AA'], 0),
        ('性状的基本单位是？', ['基因','染色体','DNA双螺旋','核糖体'], 0),
        ('减数分裂的主要作用是？', ['形成配子并保持染色体数目稳定','增加体细胞','修复损伤','提供能量'], 0),
        ('下列哪项属于变异？', ['同胞兄弟身高不同','同一人一天身高变化','成年人长胡子','婴儿会哭'], 0),
        ('DNA基本组成单位是？', ['核苷酸','氨基酸','脂肪酸','单糖'], 0),
        ('基因在染色体上的位置称为？', ['座位（位点）','终端','中心粒','着丝点'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(easy_q, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'BIO_L4_GEN_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '遗传基础', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'easy', 'score': 6, 'etime': 5,
            'steps': '识记概念并理解作用', 'keys': '基本概念', 'mistakes': '混淆术语', 'tips': '结合课本配图记忆'})

    # medium 10题：单因子或伴性遗传小题
    medium_q = [
        ('一对夫妇都是双眼皮，生出单眼皮孩子，父母基因型是？', ['Aa × Aa','AA × Aa','AA × AA','aa × aa'], 0),
        ('果蝇红眼对白眼显性，雌红眼×雄白眼，子代雄性的表现型为？', ['红眼','白眼','一半红一半白','无法判断'], 0),
        ('纯合高茎(TT)与纯合矮茎(tt)杂交，F1自交，F2矮茎比例？', ['1/4','1/2','3/4','1/8'], 0),
        ('A与a是一对等位基因，Aa与Aa杂交，显性表型比例？', ['3/4','1/2','1/4','全部'], 0),
        ('血友病为伴X隐性，正常女×病男，儿子患病概率？', ['1/2','1/4','0','3/4'], 0),
        ('ABO血型中，I^A与i杂交，子代可能血型？', ['A或O','仅A','仅O','B或O'], 0),
        ('豌豆黄色种子(Y)对绿色(y)显性，Yy × yy，黄色概率？', ['1/2','3/4','1/4','全部'], 0),
        ('某性状由显性基因控制，杂合与隐性杂交，显性表型概率？', ['1/2','3/4','1/4','全部'], 0),
        ('某家系遗传病隔代出现，更可能是？', ['常染色体隐性','常染色体显性','伴X显性','线粒体遗传'], 0),
        ('姐妹二人一矮一高，可能原因？', ['基因重组差异','环境相同导致','染色体数不同','突变一定发生'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(medium_q, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'BIO_L4_GEN_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '遗传规律', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'medium', 'score': 8, 'etime': 7,
            'steps': '列出配子与方格图计算概率', 'keys': '基因型→表现型', 'mistakes': '显隐混淆', 'tips': '先判断显隐再画图'})

    # hard 10题：二因子遗传比例
    hard_q = [
        ('红花(R)对白花(r)、圆粒(Y)对皱粒(y)显性。RrYy自交，红花圆粒比例？', ['9/16','3/16','1/16','1/4'], 0),
        ('RrYy × RrYy，白花皱粒比例？', ['1/16','3/16','9/16','6/16'], 0),
        ('RrYy × rrYy，白花圆粒比例？', ['1/4','3/8','3/16','1/8'], 1),
        ('RrYy × Rryy，红花皱粒比例？', ['3/8','1/4','9/16','1/2'], 0),
        ('RRYy × RrYy，白花比例？', ['0','1/4','1/8','3/16'], 0),
        ('RrYy × rryy，红花皱粒比例？', ['1/4','1/2','3/4','1/8'], 1),
        ('RrYy × RrYY，白花比例？', ['1/4','0','1/8','3/16'], 1),
        ('RrYY × RrYY，皱粒比例？', ['0','1/4','1/2','3/4'], 0),
        ('RrYy × RrYy，红花皱粒比例？', ['3/16','9/16','1/16','4/16'], 0),
        ('RrYy × RrYy，白花圆粒比例？', ['3/16','1/16','4/16','9/16'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(hard_q, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'BIO_L4_GEN_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '二因子遗传', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'hard', 'score': 10, 'etime': 9,
            'steps': '拆分两性状独立计算后相乘', 'keys': '独立分配', 'mistakes': '直接猜测', 'tips': '先单因子，再乘法原理'})
    return rows

def build_chinese_poetry():
    chapter = '八年级下·第二单元 古诗词鉴赏'
    subject = '语文'
    rows = []
    # 为避免重复，准备各10道不同诗句题
    easy_items = [
        ('《春晓》中"春眠不觉晓"的"晓"字意思是？', ['天亮','知道','明白','清楚'], 0),
        ('《静夜思》中"疑是地上霜"的"疑"意思是？', ['好像','怀疑','质问','确定'], 0),
        ('《江南》“莲叶何田田”中的“田田”形容？', ['茂密貌','稀疏貌','破碎貌','枯萎貌'], 0),
        ('《望天门山》中“天门中断楚江开”的“开”意为？', ['分开','打开','开始','开花'], 0),
        ('《黄鹤楼送孟浩然之广陵》中“孤帆远影碧空尽”的“尽”意为？', ['消失','结束','完全','极致'], 0),
        ('《早发白帝城》“两岸猿声啼不住”的“住”意为？', ['停止','住下','居住','掩住'], 0),
        ('《题西林壁》“不识庐山真面目”的“识”意为？', ['认识','标识','知识','熟识'], 0),
        ('《枫桥夜泊》“姑苏城外寒山寺”的“泊”意为？', ['停船','停靠车','停留','宿营'], 0),
        ('《凉州词》“醉卧沙场君莫笑”的“沙场”意为？', ['战场','沙滩','沙地','沙丘'], 0),
        ('《过故人庄》“故人具鸡黍”的“具”意为？', ['准备','工具','具备','具体'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(easy_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'CHI_L4_POET_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '字词理解', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'easy', 'score': 6, 'etime': 5,
            'steps': '联系上下文理解词义', 'keys': '通假/词类活用', 'mistakes': '脱离语境', 'tips': '回读全句再判断'})
    medium_items = [
        ('《静夜思》“疑是地上霜”使用的修辞？', ['比喻','拟人','夸张','对偶'], 0),
        ('《渡汉江》“乡书何处达”中的“乡书”指？', ['家书','家乡书店','乡下的书','古书'], 0),
        ('《出塞》“黄沙百战穿金甲”体现的意境？', ['悲壮','闲适','热闹','缠绵'], 0),
        ('《次北固山下》“潮平两岸阔”的景象特点？', ['开阔','幽深','萧瑟','混乱'], 0),
        ('《天净沙·秋思》主旨情感是？', ['漂泊思乡','喜悦赞美','离愁相思','厌世虚无'], 0),
        ('《饮酒》“采菊东篱下”流露的情感？', ['恬淡自适','激昂慷慨','沉郁悲壮','慵懒怠惰'], 0),
        ('《岳阳楼记》主旨思想？', ['先天下之忧而忧','物我两忘','达观豁达','用兵之道'], 0),
        ('《雁门太守行》意境特色？', ['悲壮苍凉','富丽堂皇','清新俊逸','闲适恬淡'], 0),
        ('《琵琶行》“同是天涯沦落人”表达的情感？', ['惺惺相惜','欢欣鼓舞','激昂战斗','厌恶'], 0),
        ('《渔家傲·秋思》词风格？', ['慷慨悲凉','清丽婉约','豪放旷达','诙谐幽默'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(medium_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'CHI_L4_POET_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '修辞/意境', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'medium', 'score': 8, 'etime': 7,
            'steps': '结合意象与语句判断', 'keys': '修辞/主旨', 'mistakes': '就词论词', 'tips': '联系上下文'})
    hard_items = [
        ('《登鹳雀楼》“欲穷千里目，更上一层楼”哲理？', ['站得高看得远/积极进取','知足常乐','随遇而安','安于现状'], 0),
        ('《观沧海》体现的思想感情？', ['建功立业/胸怀天下','儿女情长','清新自然','厌世'], 0),
        ('《岳阳楼记》“先天下之忧而忧”体现的价值观？', ['忧乐观','享乐主义','犬儒主义','功利主义'], 0),
        ('《破阵子》“了却君王天下事”表达的追求？', ['建功立业','隐居山林','经世致用','温柔富贵'], 0),
        ('《茅屋为秋风所破歌》核心主旨？', ['兼济天下','自得其乐','及时行乐','个人隐逸'], 0),
        ('《出师表》诸葛亮“鞠躬尽瘁”强调？', ['忠诚与担当','快意恩仇','清心寡欲','避世逍遥'], 0),
        ('《蜀道难》语言风格？', ['夸张奇峻','清新淡雅','沉静婉约','质朴直白'], 0),
        ('《水调歌头》“明月几时有”情感基调？', ['豪放兼婉约','凄婉','激昂','诙谐'], 0),
        ('《登高》“无边落木萧萧下”意境？', ['苍凉悲壮','热烈繁华','轻松欢快','娇柔'], 0),
        ('《念奴娇·赤壁怀古》气象？', ['雄壮阔大','清新典雅','纤巧清丽','闲适恬淡'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(hard_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'CHI_L4_POET_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '主题思想', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'hard', 'score': 10, 'etime': 9,
            'steps': '联系整首/背景分析', 'keys': '主旨/情感', 'mistakes': '断章取义', 'tips': '把握意象线索'})
    return rows

def build_english_writing():
    chapter = 'Unit 1 Writing'
    subject = '英语'
    rows = []
    # 英语写作：每难度10题，题干不同
    easy_items = [
        ('Which sentence is correct for a formal letter?', ['Dear Sir/Madam,','Hey there!','What\'s up?','Hi buddy!'], 0),
        ('Which closing is appropriate in a formal email?', ['Yours sincerely,','Cheers,','See ya,','Besties,'], 0),
        ('Which salutation suits a job application?', ['Dear Hiring Manager,','Yo!','Hi dude,','Hey bro,'], 0),
        ('Which tone is formal?', ['We would like to request...','Gimme that...','I want it now','It\'s kinda fine'], 0),
        ('Which is a polite request?', ['Could you please...?','You must...','Do it now','I command you'], 0),
        ('Which is an appropriate subject line?', ['Application for Internship','Hey!!','Cool stuff','Just saying'], 0),
        ('Which is a correct date format in formal letters?', ['September 16, 2025','9/16/25 lol','16-9-25?','Sep 16th!!!'], 0),
        ('Which phrase is formal?', ['I am writing to inform you...','BTW...','LOL','FYI only!'], 0),
        ('Which is appropriate attachment mention?', ['Please find attached...','Check this out!','See pics','Open asap'], 0),
        ('Which is formal apology?', ['We sincerely apologize for...','My bad!','Oops','Sry'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(easy_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'ENG_L4_WRIT_easy_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '正式写作', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'easy', 'score': 6, 'etime': 5,
            'steps': '识别正式语体表达', 'keys': '语域/礼貌用语', 'mistakes': '口语化', 'tips': '避免俚语'})
    medium_items = [
        ('In a persuasive essay, which transition is most appropriate?', ['Furthermore','However','Meanwhile','Suddenly'], 0),
        ('Which supports a thesis effectively?', ['Provide evidence and examples','Repeat the claim','Use slang','Ignore counterarguments'], 0),
        ('Which is a clear topic sentence?', ['Firstly, the main reason is...','Anyways...','So yeah...','Umm I think...'], 0),
        ('Which strengthens coherence?', ['Use transitions consistently','Random anecdotes','Off-topic jokes','All caps'], 0),
        ('Which is suitable counterargument response?', ['Acknowledge and refute','Insult opponents','Ignore it','Change topic'], 0),
        ('Which is precise vocabulary?', ['significant impact','cool stuff','awesome','kinda'], 0),
        ('Which improves clarity?', ['Active voice','Overly long sentences','Ambiguity','Redundancy'], 0),
        ('Which enhances persuasiveness?', ['Statistics and facts','Rumors','Hearsay','Memes'], 0),
        ('Which makes structure logical?', ['Outline before writing','Write randomly','No paragraphs','Only emojis'], 0),
        ('Which supports cohesion?', ['Refer back to thesis','Add unrelated info','Switch topics','Use slang'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(medium_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'ENG_L4_WRIT_medium_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '议论文技巧', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'medium', 'score': 8, 'etime': 7,
            'steps': '围绕论点-论据-论证展开', 'keys': '结构/衔接', 'mistakes': '堆砌空话', 'tips': '每段有主题句'})
    hard_items = [
        ('Which paragraph structure is best for a narrative essay?', ['Introduction-Body-Conclusion','Problem-Solution','Cause-Effect','Compare-Contrast'], 0),
        ('Which viewpoint fits a reflective narrative?', ['First person (I)','Second person (You)','Third person omniscient','Mixed randomly'], 0),
        ('Which opening hook fits narrative?', ['A vivid scene','A random statistic','A definition','A citation only'], 0),
        ('Which improves imagery?', ['Show, not tell','Tell everything','List facts only','Overuse adverbs'], 0),
        ('Which builds tension?', ['Foreshadowing','Flat tone','Spoilers','Irrelevant details'], 0),
        ('Which ensures coherence in narrative?', ['Chronological order','Random order','No sequence','Only dialogue'], 0),
        ('Which enhances voice?', ['Consistent perspective','Frequent shifts','Slang everywhere','Passive-only'], 0),
        ('Which strengthens conclusion?', ['Reflect on theme','Introduce new plot','Change POV','Add unrelated quote'], 0),
        ('Which is effective dialogue rule?', ['Use quotation marks','All caps','No punctuation','Random emojis'], 0),
        ('Which is suitable theme statement?', ['Growth through challenge','Just vibes','Whatever','No theme'], 0),
    ]
    for i,(stem, opts, idx) in enumerate(hard_items, start=1):
        options, ans = make_choice(opts, idx)
        rows.append({'question_id': f'ENG_L4_WRIT_hard_{i:02d}', 'subject': subject, 'chapter': chapter,
            'kp': '记叙文结构', 'qtype': '选择题', 'content': stem, 'options': options, 'answer': ans,
            'difficulty': 'hard', 'score': 10, 'etime': 9,
            'steps': '围绕情节/人物/冲突组织', 'keys': '结构/叙述视角', 'mistakes': '结构混乱', 'tips': '先列提纲'})
    return rows

def main():
    conn = sqlite3.connect(DB_PATH)
    ensure_tables(conn)
    rows = build_biology_genetics() + build_chinese_poetry() + build_english_writing()
    insert_batch(conn, rows)
    conn.close()
    print(f'✅ 已写入题目 {len(rows)} 条（生物遗传、语文古诗词、英语写作）')

if __name__ == '__main__':
    main()
