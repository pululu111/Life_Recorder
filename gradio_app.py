"""
Spirit Garden - AI 生活记录与情感关怀平台
魔搭创空间部署版本
"""

import gradio as gr
import os
import json
from datetime import datetime
from typing import Tuple, Dict, Any

# 模拟AI服务类 - 完全离线运行，不依赖外部API
class SimpleAIService:
    @staticmethod
    def analyze_emotion(text: str) -> Tuple[bool, str, Dict[str, Any]]:
        """分析文本情绪"""
        try:
            text_lower = text.lower()
            
            # 检测关键词来判断情绪
            negative_keywords = ['sad', 'depressed', 'unhappy', 'angry', 'frustrated', 'anxious', 'worried', 'stress', 'bad', 'terrible', '难过', '伤心', '沮丧', '焦虑', '害怕', '孤独', '痛苦', '压力', '糟糕', '不好', '悲', '忧', '烦', '愁', '泪', '哭', '绝望', '无助', '低落', '抑郁']
            positive_keywords = ['happy', 'joy', 'excited', 'love', 'great', 'amazing', 'wonderful', 'fantastic', 'good', 'nice', '开心', '高兴', '快乐', '满足', '幸福', '兴奋', '愉快', '轻松', '舒适', '美好', '喜欢', '爱', '笑', '欢', '愉悦', '满意', '欣慰', '安心', '温暖']
            
            negative_count = sum(1 for kw in negative_keywords if kw in text_lower)
            positive_count = sum(1 for kw in positive_keywords if kw in text_lower)
            
            if negative_count > positive_count:
                return True, "Success", {
                    "primary_emotion": "悲伤", 
                    "emotion_distribution": {"悲伤": 0.6, "焦虑": 0.4},
                    "sentiment_score": -0.5,
                    "intensity": 0.7,
                    "keywords": ["悲伤", "焦虑"],
                    "triggers": ["困难时期"],
                    "summary": "情绪较低落，可能需要一些关怀和支持",
                    "suggestions": ["请记得，每个人都会有低潮期，这是正常的", "试着做一些让您感到舒适的事情"]
                }
            elif positive_count > negative_count:
                return True, "Success", {
                    "primary_emotion": "愉悦", 
                    "emotion_distribution": {"愉悦": 0.7, "兴奋": 0.3},
                    "sentiment_score": 0.6,
                    "intensity": 0.6,
                    "keywords": ["开心", "愉悦"],
                    "triggers": ["好事发生"],
                    "summary": "情绪积极，心情愉悦",
                    "suggestions": ["继续保持这种积极的心态", "记录下这些美好的时刻"]
                }
            else:
                return True, "Success", {
                    "primary_emotion": "平静", 
                    "emotion_distribution": {"平静": 0.7, "愉悦": 0.3},
                    "sentiment_score": 0.2,
                    "intensity": 0.5,
                    "keywords": ["平和", "放松"],
                    "triggers": ["日常事务"],
                    "summary": "情绪平稳，心态平和",
                    "suggestions": ["继续保持积极心态", "适当放松休息"]
                }
        except Exception as e:
            return False, f"Error: {str(e)}", {}

    @staticmethod
    def generate_story(diaries: list) -> Tuple[bool, str, str]:
        """生成故事"""
        try:
            if not diaries:
                content = "日记内容"
            else:
                content = " ".join([d.get('content', '') for d in diaries if d.get('content')])
            
            story = f"""根据您提供的日记内容："{' '.join(content.split()[:50])}..."，AI为您创作了以下故事：

在这个充满变化的时代，每一天都是生命中独特的一章。无论是平凡的日常琐事，还是特别的经历，都构成了您人生故事的重要组成部分。

通过回顾这些珍贵的记忆片段，我们可以看到您内心的成长轨迹。每一个选择，每一次经历，都为您的人生增添了独特的色彩。

希望这个故事能让您重新感受到那些美好时光，也希望未来的每一天都能为您带来更多精彩的体验。"""
            return True, "Success", story
        except Exception as e:
            return False, f"Error: {str(e)}", ""

    @staticmethod
    def generate_image_prompt(diary_content: str, style: str = "realistic") -> Tuple[bool, str, str]:
        """生成图片提示词"""
        try:
            prompt = f"An illustration representing the feelings described in this diary: '{' '.join(diary_content.split()[:30])}...', digital art, {style} style"
            return True, "Success", prompt
        except Exception as e:
            return False, f"Error: {str(e)}", ""

# 创建服务实例
simple_ai_service = SimpleAIService()

def process_diary_entry(content: str) -> Tuple[str, str, str, str]:
    """
    处理日记条目，返回故事、情绪分析、图片提示词和处理信息
    """
    if not content or len(content.strip()) == 0:
        return (
            "请输入日记内容", 
            json.dumps({}, ensure_ascii=False), 
            "", 
            "请输入日记内容以开始分析"
        )
    
    # 生成故事
    diaries = [{'content': content}]
    story_success, _, story = simple_ai_service.generate_story(diaries)
    
    # 情绪分析
    emotion_success, _, emotion_data = simple_ai_service.analyze_emotion(content)
    
    # 图片提示词
    prompt_success, _, image_prompt = simple_ai_service.generate_image_prompt(content)
    
    # 生成处理结果信息
    result_info = f"AI已处理您的日记内容，生成了故事、情绪分析和图片提示词。"
    
    # 将情绪数据转换为JSON字符串
    emotion_json = json.dumps(emotion_data, ensure_ascii=False) if emotion_data else "{}"
    
    return story, emotion_json, image_prompt, result_info

# 创建Gradio界面
with gr.Blocks(
    title="Spirit Garden - AI 生活记录与情感关怀平台", 
    theme=gr.themes.Soft()
) as demo:
    gr.Markdown("# 🌸 Spirit Garden - AI 生活记录与情感关怀平台")
    gr.Markdown("## 记录生活点滴，AI为您生成故事与情感分析")
    
    with gr.Row():
        with gr.Column(scale=1):
            content_input = gr.TextArea(
                label="📝 输入您的日记内容",
                placeholder="请写下您今天的心情、经历或任何想记录的内容...\n例如：今天我感到很开心，因为我完成了重要的项目。",
                lines=8,
                max_lines=20
            )
            submit_btn = gr.Button("🚀 开始AI分析", variant="primary")
        
        with gr.Column(scale=1):
            story_output = gr.TextArea(
                label="📖 AI生成的故事",
                interactive=False,
                lines=8
            )
    
    with gr.Row():
        with gr.Column():
            emotion_output = gr.JSON(
                label="🧠 情绪分析结果",
                value={}
            )
        with gr.Column():
            prompt_output = gr.TextArea(
                label="🖼️ AI图片提示词",
                interactive=False,
                lines=5
            )
    
    result_info = gr.Textbox(
        label="ℹ️ 处理状态",
        value="请输入日记内容并点击分析按钮"
    )
    
    # 绑定提交事件
    submit_btn.click(
        fn=process_diary_entry,
        inputs=[content_input],
        outputs=[story_output, emotion_output, prompt_output, result_info]
    )
    
    # 添加示例
    gr.Examples(
        examples=[
            ["今天是我生日，朋友们为我准备了惊喜派对，感到非常开心和感动。"],
            ["最近工作压力很大，感觉有些疲惫和焦虑，希望能尽快调整状态。"],
            ["今天天气很好，我在公园散步，感受到了大自然的美好和平静。"],
            ["遇到了一些挫折，心情有些低落，但我知道这只是暂时的。"]
        ],
        inputs=[content_input],
        fn=lambda x: x,
        outputs=[content_input],
        label="示例日记内容"
    )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0", 
        server_port=7860,
        show_error=True,
        debug=True
    )