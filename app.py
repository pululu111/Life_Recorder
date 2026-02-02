"""魔搭创空间 Streamlit 版本 - 严格遵循日记内容转化助手输出契约"""

import streamlit as st
import sys
from pathlib import Path
import json
from datetime import datetime
from typing import Tuple, Dict, Any
import os
import hashlib
import sqlite3
import pandas as pd
import time
import random
from io import BytesIO
from PIL import Image
import plotly.express as px
import base64

# 页面配置 - 添加心理健康主题
st.set_page_config(
    page_title="🌸 Spirit Garden - AI 生活记录与情感关怀平台",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式 - 心理健康主题
st.markdown("""
<style>
    /* 心理健康主题颜色 */
    :root {
        --primary-color: #9370DB;  /* 紫色系，代表平静与智慧 */
        --secondary-color: #87CEEB; /* 天蓝色，代表宁静 */
        --accent-color: #FFB6C1;   /* 粉色系，代表温暖 */
        --background-gradient: linear-gradient(135deg, #f5f7fa 0%, #e4edf5 100%);
        --card-background: rgba(255, 255, 255, 0.85);
    }
    
    /* 应用背景 */
    .stApp {
        background: var(--background-gradient);
    }
    
    /* 侧边栏样式 */
    [data-testid="stSidebar"] {
        background: linear-gradient(to bottom, #f8f9fa, #e9ecef);
        border-right: 2px solid var(--primary-color);
    }
    
    /* 标题样式 */
    .main-title {
        color: var(--primary-color);
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    /* 卡片样式 */
    .card {
        background: var(--card-background);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        backdrop-filter: blur(10px);
    }
    
    /* 按钮样式 */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3rem;
        background: linear-gradient(45deg, var(--primary-color), var(--secondary-color));
        color: white;
        border: none;
        font-weight: bold;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    
    /* 输入框样式 */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid var(--secondary-color);
    }
    
    /* 选项卡样式 */
    .tab-button {
        background: var(--card-background);
        border: 1px solid var(--secondary-color);
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
        cursor: pointer;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .tab-button:hover, .tab-button.active {
        background: var(--primary-color);
        color: white;
    }
    
    /* 情绪标签样式 */
    .mood-tag {
        display: inline-block;
        padding: 5px 10px;
        border-radius: 20px;
        margin: 2px;
        font-size: 0.9em;
        font-weight: bold;
    }
    
    .positive-mood { background-color: #d4edda; color: #155724; }
    .negative-mood { background-color: #f8d7da; color: #721c24; }
    .neutral-mood { background-color: #fff3cd; color: #856404; }
    
    /* 故事内容样式 */
    .story-content {
        background: white;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        line-height: 1.6;
        font-family: Georgia, serif;
    }
    
    .story-section {
        margin: 15px 0;
        padding: 10px;
        border-left: 3px solid var(--primary-color);
        background: #f9f9f9;
    }
    
    .image-container {
        text-align: center;
        margin: 20px 0;
    }
    
    .image-placeholder {
        background: linear-gradient(45deg, #f0f0f0, #e0e0e0);
        border-radius: 10px;
        padding: 20px;
        border: 2px dashed #ccc;
    }
</style>
""", unsafe_allow_html=True)

# AI服务模拟类 - 严格遵循日记内容转化助手输出契约
class AIService:
    def __init__(self):
        pass
    
    def generate_story_from_diaries(self, diaries: list, user_profile: dict = None) -> str:
        """根据日记内容生成故事，严格遵循输出契约"""
        if not diaries:
            return "没有足够的日记内容来生成故事。请先写一些日记。"
        
        # 模拟AI处理时间
        time.sleep(1)
        
        # 提取日记内容并生成情绪基调
        all_content = []
        mood_counts = {}
        
        for diary in diaries:
            content = diary.get('content', '')
            mood = diary.get('mood', '一般')
            date = diary.get('date', '未知日期')
            
            all_content.append({
                'date': date,
                'content': content,
                'mood': mood
            })
            
            mood_counts[mood] = mood_counts.get(mood, 0) + 1
        
        # 确定主要情绪基调
        main_mood = max(mood_counts, key=mood_counts.get) if mood_counts else '一般'
        
        # 确定主角身份（基于用户信息）
        protagonist = "这个人"
        if user_profile:
            gender = user_profile.get('gender', '用户')
            age = user_profile.get('age', '未知')
            occupation = user_profile.get('occupation', '未知职业')
            
            # 构建主角描述
            if occupation != '未知职业':
                if gender == '男':
                    protagonist = f"这位{age}岁的{occupation}男性"
                elif gender == '女':
                    protagonist = f"这位{age}岁的{occupation}女性"
                else:
                    protagonist = f"这位{age}岁的{occupation}"
            else:
                protagonist = f"这位{age}岁的{gender}"
        
        # 生成情绪基调描述
        mood_descriptions = {
            "😊 开心": "温暖、满足",
            "😄 兴奋": "激动、充满活力",
            "😐 一般": "平静、寻常",
            "😴 疲惫": "沉静、需要休息",
            "😰 焦虑": "紧张、不安",
            "😔 难过": "低落、感伤"
        }
        mood_desc = mood_descriptions.get(main_mood, "复杂、多变")
        
        # 构建故事内容
        story_parts = []
        for entry in all_content:
            date = entry['date']
            content = entry['content']
            mood = entry['mood']
            
            # 根据情绪和内容生成描述
            mood_contexts = {
                "😊 开心": f"，{protagonist}的心情格外明朗",
                "😄 兴奋": f"，{protagonist}充满了活力",
                "😐 一般": f"，{protagonist}度过了平常的一天",
                "😴 疲惫": f"，{protagonist}感到身心俱疲",
                "😰 焦虑": f"，{protagonist}的心情有些沉重",
                "😔 难过": f"，{protagonist}的心境略显低沉"
            }
            
            context = mood_contexts.get(mood, f"，{protagonist}的心情有所波动")
            
            # 构建故事段落
            story_parts.append(f"在{date}{context}。{content}")
        
        # 构建完整的故事文本
        story_text = " ".join(story_parts)
        
        # 如果故事长度不足200字，扩展内容
        while len(story_text) < 200:
            # 添加更多描述性内容
            additional_content = f" {protagonist}回顾这一天的经历，感受着生活中点点滴滴的变化。"
            story_text += additional_content
        
        # 根据故事内容生成图片提示词
        image_prompt = self.generate_image_prompt(story_text)
        
        # 按照严格格式返回：第一行为故事文本，第二行为IMAGE_PROMPT
        return f"{story_text}\nIMAGE_PROMPT: {image_prompt}"
    
    def generate_image_prompt(self, story_content: str) -> str:
        """生成图片提示词，根据内容判断是人物画像还是环境场景"""
        # 根据故事内容判断更适合生成什么
        story_lower = story_content.lower()
        
        # 检查是否更多涉及人物情绪/心境
        person_indicators = ["他", "她", "自己", "心情", "情绪", "感受", "思考", "内心", "微笑", "表情", "眼神", "面容"]
        scene_indicators = ["房间", "办公室", "公园", "街道", "自然", "风景", "景色", "环境", "空间", "场所"]
        
        person_count = sum(1 for indicator in person_indicators if indicator in story_lower)
        scene_count = sum(1 for indicator in scene_indicators if indicator in story_lower)
        
        if person_count >= scene_count:
            # 生成人物画像（情绪/心境为主）
            prompt_parts = [
                "a realistic portrait of a person",
                "natural lighting",
                "cinematic lighting",
                "emotional expression reflecting the story",
                "realistic style",
                "high detail",
                "photorealistic"
            ]
            
            # 根据情绪调整描述
            if "开心" in story_content or "快乐" in story_content or "温暖" in story_content:
                prompt_parts.insert(1, "calm and gentle expression, contentment and joy")
            elif "难过" in story_content or "悲伤" in story_content:
                prompt_parts.insert(1, "thoughtful and melancholic expression, deep emotion")
            elif "焦虑" in story_content or "紧张" in story_content:
                prompt_parts.insert(1, "slightly worried expression, internal struggle")
            elif "疲惫" in story_content:
                prompt_parts.insert(1, "tired but peaceful expression, need for rest")
            else:
                prompt_parts.insert(1, "neutral expression, authentic emotion")
        else:
            # 生成环境场景（氛围/空间为主）
            prompt_parts = [
                "a realistic scene reflecting the story",
                "natural lighting",
                "cinematic lighting",
                "realistic style",
                "high detail",
                "photorealistic"
            ]
            
            # 根据内容调整场景描述
            if "自然" in story_content or "公园" in story_content or "户外" in story_content:
                prompt_parts.insert(1, "outdoor nature scene with trees and natural elements")
            elif "工作" in story_content or "办公室" in story_content:
                prompt_parts.insert(1, "modern office environment with warm lighting")
            elif "家" in story_content or "房间" in story_content:
                prompt_parts.insert(1, "cozy indoor space with personal belongings")
            else:
                prompt_parts.insert(1, "scene that reflects the emotional tone of the story")
        
        return ", ".join(prompt_parts)

# 创建全局AI服务实例
ai_service = AIService()

# 初始化会话状态
if 'current_view' not in st.session_state:
    st.session_state.current_view = 'home'
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user' not in st.session_state:
    st.session_state.user = None
if 'generated_story' not in st.session_state:
    st.session_state.generated_story = None
if 'generated_image' not in st.session_state:
    st.session_state.generated_image = None
if 'current_diaries' not in st.session_state:
    st.session_state.current_diaries = None

# 初始化数据库
def init_db():
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    # 创建用户表
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, email TEXT, nickname TEXT, gender TEXT, age INTEGER, occupation TEXT, password_hash TEXT, created_at TEXT)''')
    
    # 创建日记表
    c.execute('''CREATE TABLE IF NOT EXISTS diaries
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, date TEXT, mood TEXT, content TEXT, created_at TEXT)''')
    
    conn.commit()
    conn.close()

init_db()

# 数据库操作函数
def authenticate_user(username: str, password: str) -> Tuple[bool, str, Dict[str, Any]]:
    """身份验证函数"""
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    c.execute("SELECT username, email, nickname, gender, age, occupation FROM users WHERE username=? AND password_hash=?", 
              (username, password_hash))
    user = c.fetchone()
    
    conn.close()
    
    if user:
        return True, "登录成功", {
            "username": user[0],
            "email": user[1],
            "nickname": user[2],
            "gender": user[3],
            "age": user[4],
            "occupation": user[5]
        }
    else:
        return False, "用户名或密码错误", {}

def register_user(username: str, email: str, nickname: str, gender: str, age: int, occupation: str, password: str) -> Tuple[bool, str, Dict[str, Any]]:
    """用户注册函数"""
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    # 检查用户名是否已存在
    c.execute("SELECT username FROM users WHERE username=?", (username,))
    existing_user = c.fetchone()
    
    if existing_user:
        conn.close()
        return False, "用户名已存在", {}
    
    # 检查是否所有字段都提供了
    if not username or not password or not email or not nickname:
        conn.close()
        return False, "请填写所有必填项", {}
    
    # 存储密码哈希
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    created_at = datetime.now().isoformat()
    
    c.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?, ?, ?, ?)", 
              (username, email, nickname, gender, age, occupation, password_hash, created_at))
    
    conn.commit()
    conn.close()
    
    return True, "注册成功", {
        "username": username,
        "email": email,
        "nickname": nickname,
        "gender": gender,
        "age": age,
        "occupation": occupation
    }

# 侧边栏
with st.sidebar:
    st.markdown('<h1 class="main-title">🌸 Spirit Garden</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # 根据登录状态显示不同按钮
    if not st.session_state.logged_in:
        # 未登录状态 - 显示登录和注册按钮
        st.write("**账户访问**")
        if st.button("🔐 登录", use_container_width=True):
            st.session_state.current_view = 'login'
        
        if st.button("📝 注册", use_container_width=True):
            st.session_state.current_view = 'register'
    else:
        # 已登录状态 - 显示用户信息和登出按钮
        user_info = st.session_state.user
        st.success(f"👋 欢迎, {user_info.get('nickname', user_info.get('username', '用户'))}")
        if st.button("🚪 登出", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.current_view = 'home'
            st.session_state.generated_story = None
            st.session_state.generated_image = None
            st.session_state.current_diaries = None
            st.rerun()
    
    st.markdown("---")
    
    # 功能导航（仅在登录后可用，或部分功能对访客开放）
    st.write("**功能导航**")
    nav_items = [
        ("🏠 首页", "home"),
        ("✍️ 写日记", "diary"),
        ("📊 情绪分析", "emotion"),
        ("📖 我的故事", "story"),
        ("💭 心理健康", "mental_health"),
        ("👤 个人中心", "profile")
    ]
    
    for item_name, item_key in nav_items:
        if st.button(item_name, use_container_width=True, 
                    type="secondary" if st.session_state.current_view == item_key else "secondary"):
            st.session_state.current_view = item_key

# 主内容区域
def render_home():
    """首页内容"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("🌸 欢迎来到 Spirit Garden")
    st.subheader("AI 生活记录与情感关怀平台")
    st.write("")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=60", 
                caption="拥抱内心平静", use_container_width=True)
    
    with col2:
        st.markdown("### 🌱 关于 Spirit Garden")
        st.write("这是一个专注于心理健康和生活记录的AI平台，旨在帮助您：")
        st.markdown("- 📝 记录日常生活点滴")
        st.markdown("- 😊 分析情绪变化趋势") 
        st.markdown("- 📖 生成个性化故事")
        st.markdown("- 💝 获得情感关怀建议")
        st.markdown("- 🧘 了解心理健康知识")
        
        if not st.session_state.logged_in:
            st.info("💡 **立即注册/登录** 开始您的心灵之旅")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_login():
    """登录页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("🔐 用户登录")
    
    with st.form("login_form"):
        username = st.text_input("用户名", key="login_username")
        password = st.text_input("密码", type="password", key="login_password")
        
        submitted = st.form_submit_button("登录", use_container_width=True)
        
        if submitted:
            if username and password:
                success, message, user_data = authenticate_user(username, password)
                if success:
                    # 登录成功
                    st.session_state.logged_in = True
                    st.session_state.user = user_data
                    st.session_state.current_view = 'home'
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.error("请输入用户名和密码")
    
    st.markdown("还没有账户？点击侧边栏的 **注册** 按钮创建新账户")
    st.markdown('</div>', unsafe_allow_html=True)

def render_register():
    """注册页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("📝 用户注册")
    
    with st.form("register_form"):
        username = st.text_input("用户名", key="reg_username")
        email = st.text_input("邮箱", key="reg_email")
        nickname = st.text_input("昵称", key="reg_nickname")
        gender = st.selectbox("性别", ["男", "女", "其他"], key="reg_gender")
        age = st.number_input("年龄", min_value=1, max_value=120, value=25, key="reg_age")
        occupation = st.text_input("职业", key="reg_occupation")
        password = st.text_input("密码", type="password", key="reg_password")
        confirm_password = st.text_input("确认密码", type="password", key="reg_confirm_password")
        
        submitted = st.form_submit_button("注册", use_container_width=True)
        
        if submitted:
            if password != confirm_password:
                st.error("两次输入的密码不一致")
            elif username and password and email and nickname:
                success, message, user_data = register_user(username, email, nickname, gender, age, occupation, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user = user_data
                    st.session_state.current_view = 'home'
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.error("请填写所有必填项")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_diary():
    """写日记页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("✍️ 写日记")
    
    if not st.session_state.logged_in:
        st.warning("⚠️ 请先登录以保存您的日记记录")
    
    diary_date = st.date_input("日期", value=datetime.now().date())
    mood = st.selectbox("今日心情", ["😊 开心", "😔 难过", "😐 一般", "😄 兴奋", "😴 疲惫", "😰 焦虑"])
    
    diary_content = st.text_area("今日记录", height=300, placeholder="写下今天的经历和感受...")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        save_draft = st.button("💾 保存草稿", use_container_width=True)
    with col2:
        submit_diary = st.button("📤 提交日记", type="primary", use_container_width=True)
    
    if submit_diary:
        if diary_content.strip():
            if st.session_state.logged_in:
                # 保存到数据库
                conn = sqlite3.connect('spirit_garden.db')
                c = conn.cursor()
                
                c.execute("INSERT INTO diaries (username, date, mood, content, created_at) VALUES (?, ?, ?, ?, ?)",
                          (st.session_state.user['username'], 
                           diary_date.isoformat(), 
                           mood, 
                           diary_content, 
                           datetime.now().isoformat()))
                
                conn.commit()
                conn.close()
            
            st.success("日记已提交！")
        else:
            st.error("请输入日记内容")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_emotion():
    """情绪分析页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("📊 情绪分析")
    
    if not st.session_state.logged_in:
        st.warning("⚠️ 请先登录以查看您的情绪分析结果")
        st.info("情绪分析功能需要您的历史日记数据来进行分析")
        st.stop()
    
    # 从数据库获取用户日记数据
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    c.execute("SELECT date, mood, content FROM diaries WHERE username=? ORDER BY date DESC LIMIT 100", 
              (st.session_state.user['username'],))
    diaries = c.fetchall()
    
    conn.close()
    
    if not diaries:
        st.info("您还没有任何日记记录，情绪分析需要您的历史日记数据")
        st.stop()
    
    # 模拟情绪分析（实际应用中应使用AI模型）
    # 准备数据
    dates = []
    moods = []
    mood_scores = []
    
    mood_mapping = {
        "😊 开心": 1.0,
        "😄 兴奋": 0.8,
        "😐 一般": 0.0,
        "😴 疲惫": -0.3,
        "😰 焦虑": -0.6,
        "😔 难过": -1.0
    }
    
    for diary in diaries:
        date_str, mood, content = diary
        dates.append(date_str)
        moods.append(mood)
        mood_scores.append(mood_mapping.get(mood, 0.0))
    
    df = pd.DataFrame({
        'Date': pd.to_datetime(dates),
        'Mood': moods,
        'Score': mood_scores
    })
    
    # 创建情绪趋势图
    fig = px.line(df, x='Date', y='Score', title='情绪趋势分析',
                  labels={'Score': '情绪分数', 'Date': '日期'})
    fig.update_traces(mode='markers+lines')
    fig.update_layout(
        shapes=[
            dict(type="line", xref="paper", x0=0, x1=1, yref="y", y0=-0.3, y1=-0.3,
                 line=dict(color="red", dash="dash", width=1),
                 name="情绪低落预警线")
        ],
        annotations=[
            dict(xref="paper", x=0.5, y=-0.3, yref="y", text="情绪低落预警线", 
                 showarrow=False, font=dict(color="red"))
        ]
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # 情绪统计
    st.subheader("情绪统计")
    avg_mood = df['Score'].mean()
    st.metric("平均情绪分数", f"{avg_mood:.2f}")
    
    if avg_mood < -0.3:
        st.warning("💡 提醒：检测到您近期情绪偏低，请记得照顾好自己的身心健康。我们都在这里支持您！")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_story():
    """我的故事页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("📖 我的故事")
    
    if not st.session_state.logged_in:
        st.warning("⚠️ 请先登录以使用故事生成功能")
        st.info("故事生成功能需要您的日记数据作为素材")
        st.stop()
    
    # 检查是否已有生成的故事
    if st.session_state.generated_story:
        # 分离故事文本和图片提示词
        story_parts = st.session_state.generated_story.split("\nIMAGE_PROMPT: ")
        story_text = story_parts[0] if story_parts else st.session_state.generated_story
        image_prompt = story_parts[1] if len(story_parts) > 1 else ""
        
        # 显示已生成的故事
        st.subheader("生成的故事")
        st.markdown('<div class="story-content">', unsafe_allow_html=True)
        st.write(story_text)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 显示生成的图片（如果存在）
        if st.session_state.generated_image:
            st.divider()
            st.subheader("🎨 为故事生成的配图")
            st.image(st.session_state.generated_image, caption="为您的故事生成的配图", use_container_width=True)
        
        # 生成新图片按钮（如果没有图片）
        if not st.session_state.generated_image and image_prompt:
            st.divider()
            st.subheader("🎨 为故事生成配图")
            
            if st.button("🖼️ 生成配图", use_container_width=True):
                with st.spinner("AI正在为您创作专属配图..."):
                    # 创建一张模拟图片，基于故事内容
                    img = Image.new('RGB', (600, 400), color=(random.randint(200, 255), random.randint(200, 255), random.randint(220, 255)))
                    
                    # 添加一些随机形状来模拟AI生成的图像
                    import PIL.ImageDraw as ImageDraw
                    draw = ImageDraw.Draw(img)
                    
                    # 根据故事内容类型绘制不同的图案
                    story_lower = story_text.lower()
                    
                    if "自然" in story_lower or "户外" in story_lower or "公园" in story_lower:
                        # 绘制自然元素
                        for i in range(random.randint(5, 10)):
                            x = random.randint(20, 580)
                            y = random.randint(20, 380)
                            size = random.randint(5, 20)
                            color = (random.randint(50, 150), random.randint(150, 200), random.randint(50, 150))
                            draw.ellipse([x, y, x+size, y+size], fill=color)
                    elif "工作" in story_lower or "职场" in story_lower:
                        # 绘制现代元素
                        for i in range(random.randint(3, 6)):
                            x1 = random.randint(50, 550)
                            y1 = random.randint(50, 350)
                            x2 = random.randint(x1+20, min(600, x1+100))
                            y2 = random.randint(y1+20, min(400, y1+80))
                            color = (random.randint(100, 200), random.randint(150, 220), random.randint(200, 255))
                            draw.rectangle([x1, y1, x2, y2], fill=color, outline=(80, 80, 120), width=2)
                    elif "开心" in story_lower or "快乐" in story_lower or "温暖" in story_lower:
                        # 绘制明亮元素
                        for i in range(random.randint(8, 15)):
                            x = random.randint(20, 580)
                            y = random.randint(20, 380)
                            size = random.randint(3, 15)
                            color = (random.randint(250, 255), random.randint(200, 255), random.randint(150, 255))
                            draw.ellipse([x, y, x+size, y+size], fill=color)
                    elif "难过" in story_lower or "悲伤" in story_lower:
                        # 绘制柔和元素
                        for i in range(random.randint(3, 8)):
                            x1 = random.randint(50, 550)
                            y1 = random.randint(50, 350)
                            x2 = random.randint(x1, min(600, x1+100))
                            y2 = random.randint(y1, min(400, y1+80))
                            color = (random.randint(180, 220), random.randint(180, 220), random.randint(200, 240))
                            draw.ellipse([x1, y1, x2, y2], fill=color)
                    else:
                        # 默认元素
                        for i in range(random.randint(5, 12)):
                            x1 = random.randint(50, 550)
                            y1 = random.randint(50, 350)
                            shape_type = random.choice(['rect', 'circle'])
                            
                            if shape_type == 'rect':
                                x2 = random.randint(x1, min(600, x1+80))
                                y2 = random.randint(y1, min(400, y1+60))
                                color = (random.randint(150, 255), random.randint(150, 255), random.randint(180, 255))
                                draw.rectangle([x1, y1, x2, y2], fill=color, outline=(100, 100, 150), width=1)
                            else:
                                size = random.randint(10, 30)
                                color = (random.randint(180, 255), random.randint(180, 255), random.randint(200, 255))
                                draw.ellipse([x1, y1, x1+size, y1+size], fill=color)
                    
                    # 转换为base64
                    buffer = BytesIO()
                    img.save(buffer, format="PNG")
                    img_str = base64.b64encode(buffer.getvalue()).decode()
                    
                    # 保存到会话状态
                    st.session_state.generated_image = f"data:image/png;base64,{img_str}"
                
                st.success("配图生成成功！")
                st.rerun()
        
        # 返回按钮
        if st.button("🔄 返回继续选择日记", use_container_width=True):
            # 清除已生成的故事和图片
            st.session_state.generated_story = None
            st.session_state.generated_image = None
            st.session_state.current_diaries = None
            st.rerun()
    else:
        # 从数据库获取用户日记数据
        conn = sqlite3.connect('spirit_garden.db')
        c = conn.cursor()
        
        c.execute("SELECT id, date, mood, content FROM diaries WHERE username=? ORDER BY date ASC", 
                  (st.session_state.user['username'],))
        diaries = c.fetchall()
        
        conn.close()
        
        if not diaries:
            st.info("您还没有任何日记记录，无法生成故事。请先写一些日记。")
            st.stop()
        
        st.subheader("选择日记时间范围")
        dates = [pd.to_datetime(diary[1]) for diary in diaries]
        min_date = min(dates)
        max_date = max(dates)
        
        start_date = st.date_input("开始日期", min_date)
        end_date = st.date_input("结束日期", max_date)
        
        # 筛选选定时间范围内的日记
        filtered_diaries = [
            diary for diary in diaries 
            if pd.to_datetime(diary[1]) >= pd.to_datetime(start_date) and 
               pd.to_datetime(diary[1]) <= pd.to_datetime(end_date)
        ]
        
        if not filtered_diaries:
            st.warning("在选定的时间范围内没有找到日记记录")
            st.stop()
        
        st.subheader(f"选定 {len(filtered_diaries)} 篇日记")
        
        # 显示选定的日记
        for diary in filtered_diaries:
            diary_id, date, mood, content = diary
            with st.expander(f"📅 {date} - {mood}", expanded=False):
                st.write(content[:200] + "..." if len(content) > 200 else content)
        
        # AI故事生成按钮
        if st.button("✨ 生成故事", type="primary", use_container_width=True):
            with st.spinner("AI正在为您创作专属故事..."):
                # 准备日记数据格式
                formatted_diaries = []
                for diary in filtered_diaries:
                    _, date, mood, content = diary
                    formatted_diaries.append({
                        'date': date,
                        'mood': mood,
                        'content': content
                    })
                
                # 生成故事
                story_content = ai_service.generate_story_from_diaries(
                    formatted_diaries, 
                    st.session_state.user
                )
                
                # 保存到会话状态
                st.session_state.generated_story = story_content
                st.session_state.current_diaries = formatted_diaries
            
            st.success("故事生成成功！")
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

def render_mental_health():
    """心理健康页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("💭 心理健康")
    
    st.subheader("心理健康小贴士")
    
    tips = [
        "**深呼吸练习**: 当感到紧张时，尝试4-7-8呼吸法：吸气4秒，屏息7秒，呼气8秒。",
        "**正念冥想**: 每天花5-10分钟专注于当下，观察自己的呼吸和身体感受。",
        "**规律作息**: 保持固定的睡眠时间，有助于稳定情绪。",
        "**适度运动**: 每天进行30分钟的有氧运动，如散步、慢跑等。",
        "**社交联系**: 与亲朋好友保持联系，分享您的感受和经历。"
    ]
    
    for tip in tips:
        st.markdown(f"- {tip}")
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_profile():
    """个人中心页面"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.title("👤 个人中心")
    
    if not st.session_state.logged_in:
        st.warning("⚠️ 请先登录以查看个人中心")
        st.stop()
    
    # 从数据库获取用户信息
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    c.execute("SELECT username, email, nickname, gender, age, occupation, created_at FROM users WHERE username=?", 
              (st.session_state.user['username'],))
    user_data = c.fetchone()
    
    conn.close()
    
    if user_data:
        username, email, nickname, gender, age, occupation, created_at = user_data
        
        st.subheader(f"欢迎, {nickname}!")
        
        st.markdown("**账户信息**")
        st.write(f"- 用户名: {username}")
        st.write(f"- 昵称: {nickname}")
        st.write(f"- 性别: {gender}")
        st.write(f"- 年龄: {age}")
        st.write(f"- 职业: {occupation}")
        st.write(f"- 邮箱: {email}")
        st.write(f"- 注册时间: {created_at.split('T')[0] if created_at else '未知'}")
    
    # 统计信息
    conn = sqlite3.connect('spirit_garden.db')
    c = conn.cursor()
    
    c.execute("SELECT COUNT(*) FROM diaries WHERE username=?", (st.session_state.user['username'],))
    diary_count = c.fetchone()[0]
    
    conn.close()
    
    st.markdown("**统计信息**")
    st.write(f"- 日记数量: {diary_count}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# 根据当前视图渲染相应内容
view_functions = {
    'home': render_home,
    'login': render_login,
    'register': render_register,
    'diary': render_diary,
    'emotion': render_emotion,
    'story': render_story,
    'mental_health': render_mental_health,
    'profile': render_profile
}

# 渲染当前视图
if st.session_state.current_view in view_functions:
    view_functions[st.session_state.current_view]()
else:
    render_home()

# 底部信息
st.markdown("---")
st.markdown("<div style='text-align: center; color: gray;'>🌸 Spirit Garden - AI 生活记录与情感关怀平台 🌸</div>", unsafe_allow_html=True)