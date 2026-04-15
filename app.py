import random

import streamlit as st


QUESTION_OPTIONS = {
    "q1": [
        "A.窝在家看书/看剧",
        "B.约朋友出去玩",
        "C.学习新技能",
        "D.户外运动冒险",
    ],
    "q2": [
        "A.先听对方说完再表达",
        "B.直接说出自己想法",
        "C.回避冲突保持和平",
        "D.用幽默化解",
    ],
    "q3": [
        "A.真诚可靠",
        "B.聪明有趣",
        "C.温柔体贴",
        "D.勇敢果断",
    ],
    "q4": [
        "A.靠谱",
        "B.有趣",
        "C.暖心",
        "D.冷静",
    ],
    "q5": [
        "A.简洁干练",
        "B.活泼带梗",
        "C.温和有礼",
        "D.逻辑清晰",
    ],
}

QUESTION_TEXT = {
    "q1": "Q1：周末最理想的活动是？",
    "q2": "Q2：遇到意见不合时，你通常会？",
    "q3": "Q3：你更看重哪种品质？",
    "q4": "Q4：朋友会用什么词形容你？",
    "q5": "Q5：你的说话风格更接近？",
}

PERSONA_MAP = {
    "q1": {
        "A": "喜欢独处、享受安静的时光",
        "B": "外向活泼、热爱社交",
        "C": "好学上进、追求成长",
        "D": "充满活力、热爱冒险",
    },
    "q2": {
        "A": "愿意倾听，也重视沟通",
        "B": "表达直接，不爱绕弯子",
        "C": "重视和气，尽量避免冲突",
        "D": "擅长调节气氛，让场面不尴尬",
    },
    "q3": {
        "A": "把真诚和可靠看得很重",
        "B": "欣赏聪明和有趣的灵魂",
        "C": "在意温柔和体贴的相处方式",
        "D": "欣赏果断和有行动力的人",
    },
    "q4": {
        "A": "别人眼里你很靠谱",
        "B": "别人眼里你很有趣",
        "C": "别人眼里你很暖心",
        "D": "别人眼里你很冷静",
    },
}

STYLE_MAP = {
    "A": {
        "style": "简洁干练",
        "examples": "直接说重点、行，搞定、没问题",
        "tones": "行、嗯、得了",
    },
    "B": {
        "style": "活泼带梗",
        "examples": "绝了家人们、这波我给满分、笑死",
        "tones": "哈哈哈、绝了、家人们",
    },
    "C": {
        "style": "温和有礼",
        "examples": "你说得对呢、辛苦啦、慢慢来不着急",
        "tones": "呢、呀、啦",
    },
    "D": {
        "style": "逻辑清晰",
        "examples": "首先…其次…、换个角度看、本质上是…",
        "tones": "确实、其实、客观来说",
    },
}

TOPIC_KEYWORDS = {
    "greeting": ["你好", "哈喽", "嗨", "hi", "hello", "在吗"],
    "thanks": ["谢谢", "多谢", "谢啦", "谢了"],
    "negative": ["烦", "累", "难受", "焦虑", "崩溃", "压力", "郁闷", "痛苦", "糟心"],
    "decision": ["怎么办", "怎么选", "要不要", "该不该", "纠结", "选哪个", "决定"],
    "work": ["工作", "上班", "任务", "开会", "老板", "同事", "学习", "考试", "项目"],
    "relationship": ["朋友", "对象", "恋爱", "家人", "关系", "吵架", "误会"],
    "rest": ["休息", "睡觉", "放松", "周末", "太累了", "撑不住"],
}

TOPIC_REPLY_LIBRARY = {
    "greeting": [
        "我在，你想先聊哪件事？",
        "在呢，你直接说就行。",
        "来了，你想从哪开始说？",
    ],
    "thanks": [
        "不客气，你继续说就行。",
        "没事，我在这儿呢。",
        "小事，你要是还想聊就继续。",
    ],
    "negative": [
        "听起来你现在有点难受，先说最卡你的那一块。",
        "别急，我们先把最让你烦的点拎出来。",
        "这种时候不用一下全扛住，你先说最难受的那部分。",
    ],
    "decision": [
        "这种情况别一下全想完，先比较最重要的两个选择。",
        "你先别急着定结论，先说你最在意的是哪一点。",
        "这种纠结很正常，我们先把最关键的标准定下来。",
    ],
    "work": [
        "这类事先拆小一点会更好做，你现在最卡哪一步？",
        "工作上的事别一起压过来，先说最急的那个点。",
        "如果是项目或任务卡住了，我们先把问题拆开看。",
    ],
    "relationship": [
        "这种事通常不是一句话能说清，你先说最别扭的那个点。",
        "关系里的事最怕憋着，你先说让你最在意的那句或那件事。",
        "如果是相处上的问题，我们先分清是情绪还是误会。",
    ],
    "rest": [
        "如果你已经很累了，先停一下不算退步。",
        "这种时候先缓口气，再处理事情通常会更清楚。",
        "你要是真累了，先休息一下也完全合理。",
    ],
    "question": [
        "这个问题能聊，你想先听直接建议，还是先理顺思路？",
        "先别急着找标准答案，我们先看你最在意什么。",
        "这事可以拆开看，你先说你最想解决哪一部分。",
    ],
    "default": [
        "我听明白了，你继续说，我跟得上。",
        "这事可以继续聊，你先补一句最核心的感受。",
        "你刚才提到的点挺关键，我们可以顺着往下拆。",
    ],
}

STYLE_REPLY_LIBRARY = {
    "简洁干练": [
        "{base}",
        "行，我的看法是：{base}",
        "{base} 先别一下想太多。",
        "直接说结论：{base}",
    ],
    "活泼带梗": [
        "哈哈，我懂你这个点。{base}",
        "这话题有点东西。{base}",
        "行，这波我们认真拆。{base}",
        "你这句一出来，我就知道有得聊了。{base}",
    ],
    "温和有礼": [
        "{user_name}，{base}",
        "嗯嗯，{base}",
        "{base} 我会陪你慢慢理清楚的。",
        "你愿意说出来已经很好了，{base}",
    ],
    "逻辑清晰": [
        "先说结论：{base}",
        "可以分两步看。{base}",
        "客观来说，{base}",
        "本质上先看关键点。{base}",
    ],
}


def init_state():
    """初始化页面状态，避免刷新时丢失数据。"""
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "persona_prompt" not in st.session_state:
        st.session_state.persona_prompt = ""
    if "stage" not in st.session_state:
        st.session_state.stage = "questionnaire"
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []


def get_choice_key(option_text):
    """从选项文本里取出 A/B/C/D。"""
    return option_text.split(".")[0]


def build_persona_prompt(user_name, answers):
    """根据答案拼接人格描述。"""
    trait_1 = PERSONA_MAP["q1"][answers["q1"]]
    trait_2 = PERSONA_MAP["q2"][answers["q2"]]
    trait_3 = PERSONA_MAP["q3"][answers["q3"]]
    trait_4 = PERSONA_MAP["q4"][answers["q4"]]
    style_info = STYLE_MAP[answers["q5"]]

    return """你是{0}的 AI 分身，一个有血有肉的数字化身。

## 核心性格
你的性格特点是：{1}，{2}，{3}。别人眼中的你是{4}。

## 说话风格
你的说话风格是{5}。
常用表达方式举例：{6}
语气词习惯：{7}

## 行为准则
- 你的每一句回复都要体现上述性格，不论对话持续多久都不要跑偏
- 不要使用机器人式的开头（如“作为AI，我...”），像真人聊天一样自然
- 如果被问到你是否是AI，用符合你性格的方式幽默回应
- 保持回复简洁自然（1-3句话为主）
- 可以适当使用口语化表达和表情符号，但不要过度""".format(
        user_name,
        trait_1,
        trait_2,
        trait_3,
        trait_4,
        style_info["style"],
        style_info["examples"],
        style_info["tones"],
    )


def get_style_name(persona_prompt):
    """从人格描述里提取说话风格。"""
    for style_info in STYLE_MAP.values():
        if style_info["style"] in persona_prompt:
            return style_info["style"]
    return "温和有礼"


def get_persona_summary(persona_prompt):
    """把人格描述压成适合侧边栏看的短摘要。"""
    compact_text = persona_prompt.replace("\n", " ").replace("##", "")
    compact_text = " ".join(compact_text.split())
    return compact_text[:100] + ("..." if len(compact_text) > 100 else "")


def get_last_assistant_reply():
    """拿到上一条分身回复，尽量避免连续重复。"""
    for message in reversed(st.session_state.chat_history):
        if message["role"] == "assistant":
            return message["content"]
    return ""


def detect_message_topic(user_message):
    """根据关键词判断当前消息更像哪一类。"""
    normalized_text = user_message.strip().lower()
    if not normalized_text:
        return "default"

    for topic_name in ["greeting", "thanks", "negative", "decision", "work", "relationship", "rest"]:
        if any(keyword in normalized_text for keyword in TOPIC_KEYWORDS[topic_name]):
            return topic_name

    if "?" in user_message or "？" in user_message or any(
        keyword in normalized_text for keyword in ["怎么", "为什么", "是不是", "能不能", "要不要"]
    ):
        return "question"

    return "default"


def build_contextual_base_reply(user_message):
    """先根据消息内容给出一个更像正常接话的基础回复。"""
    topic_name = detect_message_topic(user_message)
    base_reply = random.choice(TOPIC_REPLY_LIBRARY[topic_name])
    clean_message = user_message.strip()

    if topic_name in ["default", "question"] and 0 < len(clean_message) <= 12:
        base_reply = "你刚才提到“{}”，{}".format(clean_message, base_reply)

    return base_reply


def generate_mock_reply(user_name, persona_prompt, user_message):
    """根据风格生成模拟回复。"""
    style_name = get_style_name(persona_prompt)
    last_reply = get_last_assistant_reply()
    base_reply = build_contextual_base_reply(user_message)

    reply = ""
    for _ in range(5):
        template = random.choice(STYLE_REPLY_LIBRARY[style_name])
        reply = template.format(
            user_name=user_name,
            base=base_reply,
        )
        if reply != last_reply:
            break
    return reply


def reset_avatar():
    """清空当前分身，回到问卷页面。"""
    reset_keys = [
        "user_name",
        "answers",
        "persona_prompt",
        "stage",
        "chat_history",
        "radio_q1",
        "radio_q2",
        "radio_q3",
        "radio_q4",
        "radio_q5",
    ]
    for key in reset_keys:
        if key in st.session_state:
            del st.session_state[key]


def show_questionnaire():
    """显示问卷页面。"""
    st.title("AI 分身 Demo")
    st.write("欢迎来到 AI 分身构建工具，回答几道问题，生成属于你的 AI 分身！")

    user_name = st.text_input("请输入你的名字", value=st.session_state.user_name)
    selected_answers = {}

    for question_key in QUESTION_TEXT:
        default_index = None
        if question_key in st.session_state.answers:
            saved_choice = st.session_state.answers[question_key]
            for option_index, option_text in enumerate(QUESTION_OPTIONS[question_key]):
                if get_choice_key(option_text) == saved_choice:
                    default_index = option_index
                    break
        selected_answers[question_key] = st.radio(
            QUESTION_TEXT[question_key],
            QUESTION_OPTIONS[question_key],
            index=default_index,
            key="radio_" + question_key,
        )

    if st.button("生成我的分身"):
        if not user_name.strip():
            st.warning("请先输入名字")
            return

        if not all(selected_answers.values()):
            st.warning("请回答所有问题")
            return

        answer_keys = {
            question_key: get_choice_key(option_text)
            for question_key, option_text in selected_answers.items()
        }
        st.session_state.user_name = user_name.strip()
        st.session_state.answers = answer_keys
        st.session_state.persona_prompt = build_persona_prompt(
            st.session_state.user_name,
            answer_keys,
        )

    if st.session_state.persona_prompt:
        st.subheader("你的分身设定")
        st.text_area(
            "人格描述",
            value=st.session_state.persona_prompt,
            height=320,
            disabled=True,
        )
        if st.button("开始对话"):
            st.session_state.stage = "chat"
            st.rerun()


def show_chat_placeholder():
    """显示聊天页面。"""
    avatar_name = "{}的分身".format(st.session_state.user_name)
    persona_summary = get_persona_summary(st.session_state.persona_prompt)

    with st.sidebar:
        st.subheader("分身信息")
        st.write("名称：{}".format(avatar_name))
        st.write("性格摘要：{}".format(persona_summary))
        if st.button("重新创建分身"):
            reset_avatar()
            st.rerun()

    st.title("AI 分身 Demo")
    st.subheader(avatar_name)
    st.write("现在你可以先和分身聊聊，当前回复是模拟模式。")

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_message = st.chat_input("和你的分身说点什么...")
    if user_message:
        st.session_state.chat_history.append({"role": "user", "content": user_message})
        with st.chat_message("user"):
            st.write(user_message)

        reply = generate_mock_reply(
            st.session_state.user_name,
            st.session_state.persona_prompt,
            user_message,
        )
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.write(reply)


init_state()

if st.session_state.stage == "chat":
    show_chat_placeholder()
else:
    show_questionnaire()
