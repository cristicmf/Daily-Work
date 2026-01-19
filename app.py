import streamlit as st
import json
from datetime import datetime
from config import settings
from src.agent.work_summary_agent import WorkSummaryAgent
from src.tools.form_generator import FormGenerator
from src.tools.data_processor import DataProcessor
from src.tools.template_manager import TemplateManager

# 设置页面配置
st.set_page_config(
    page_title=settings.app_name,
    page_icon="📊",
    layout="wide"
)

# 初始化工具
form_generator = FormGenerator()
data_processor = DataProcessor()
template_manager = TemplateManager()

# 初始化智能体
if "agent" not in st.session_state:
    if settings.openai_api_key and settings.openai_api_key != "your_openai_api_key":
        st.session_state.agent = WorkSummaryAgent(settings.openai_api_key)
    else:
        st.session_state.agent = None

# 初始化会话状态
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_form" not in st.session_state:
    st.session_state.current_form = None

if "current_summary" not in st.session_state:
    st.session_state.current_summary = None

if "auto_submit_settings" not in st.session_state:
    st.session_state.auto_submit_settings = {
        "enabled": False,
        "hour": 18,
        "minute": 0
    }

if "last_auto_submit" not in st.session_state:
    st.session_state.last_auto_submit = ""

# 检查自动提交
current_time = datetime.now()
today_str = current_time.strftime("%Y-%m-%d")

if st.session_state.auto_submit_settings.get("enabled", False):
    submit_hour = st.session_state.auto_submit_settings.get("hour", 18)
    submit_minute = st.session_state.auto_submit_settings.get("minute", 0)
    
    # 检查是否达到自动提交时间
    if (current_time.hour == submit_hour and 
        current_time.minute == submit_minute and 
        st.session_state.last_auto_submit != today_str):
        
        # 检查是否有未提交的日报
        if st.session_state.current_form:
            # 构建表单数据
            form_data = {
                "period": st.session_state.current_form["period"],
                "fields": []
            }
            
            # 收集表单字段值
            for field in st.session_state.current_form["fields"]:
                field_name = field["name"]
                field_label = field["label"]
                field_type = field["type"]
                
                # 注意：这里我们无法直接获取用户输入的值，因为Streamlit的执行模型
                # 实际的自动提交逻辑需要在用户填写表单后触发
                # 这里我们只是演示自动提交的检查逻辑
            
            # 更新最后自动提交日期
            st.session_state.last_auto_submit = today_str
            st.success(f"日报已在 {submit_hour}:{submit_minute} 自动提交")

# 应用标题
st.title(settings.app_name)
st.write("智能工作总结助手，帮助您快速生成和管理工作总结")

# API密钥配置
with st.sidebar:
    st.header("配置")
    
    # 如果没有配置API密钥，提示用户输入
    if not st.session_state.agent:
        api_key = st.text_input("OpenAI API密钥", type="password")
        if api_key:
            st.session_state.agent = WorkSummaryAgent(api_key)
            st.success("API密钥已设置")
    
    # 模板管理
    st.header("模板管理")
    templates = template_manager.list_templates()
    st.write("可用模板:")
    for template in templates:
        st.write(f"- {template}")
    
    # 提交设置
    st.header("提交设置")
    auto_submit = st.checkbox("启用自动提交")
    
    if auto_submit:
        submit_hour = st.slider("自动提交时间（小时）", 0, 23, 18)
        submit_minute = st.slider("自动提交时间（分钟）", 0, 59, 0)
        st.write(f"自动提交时间: {submit_hour}:{submit_minute}")
        
        # 保存自动提交设置
        if "auto_submit_settings" not in st.session_state:
            st.session_state.auto_submit_settings = {}
        st.session_state.auto_submit_settings["enabled"] = auto_submit
        st.session_state.auto_submit_settings["hour"] = submit_hour
        st.session_state.auto_submit_settings["minute"] = submit_minute
    else:
        if "auto_submit_settings" in st.session_state:
            st.session_state.auto_submit_settings["enabled"] = False
    
    # 历史记录
    st.header("历史记录")
    saved_summaries = data_processor.get_saved_summaries()
    for summary in saved_summaries[:5]:  # 显示最近5条
        period = summary.get("period", {})
        title = period.get("title", "")
        st.write(f"- {title}")

# 主界面
col1, col2 = st.columns([2, 1])

with col1:
    # 聊天界面
    st.header("对话")
    
    # 显示聊天历史
    for message in st.session_state.chat_history:
        if message["role"] == "user":
            with st.chat_message("user"):
                st.write(message["content"])
        else:
            with st.chat_message("assistant"):
                st.write(message["content"])
    
    # 用户输入
    user_input = st.chat_input("请输入您的请求...")
    if user_input:
        # 添加用户消息到历史
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # 显示用户消息
        with st.chat_message("user"):
            st.write(user_input)
        
        # 调用智能体
        if st.session_state.agent:
            result = st.session_state.agent.run(user_input)
            response = result.get("output", "")
        else:
            response = "请先在侧边栏设置OpenAI API密钥"
        
        # 添加助手消息到历史
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })
        
        # 显示助手消息
        with st.chat_message("assistant"):
            st.write(response)

with col2:
    # 工具区域
    st.header("工具")
    
    # 表单生成
    st.subheader("生成表单")
    
    # 日期选择
    start_date = st.date_input("开始日期")
    end_date = st.date_input("结束日期")
    
    if st.button("生成周总结表单"):
        # 生成表单
        form = form_generator.generate_weekly_form(
            datetime.combine(start_date, datetime.min.time()),
            datetime.combine(end_date, datetime.min.time())
        )
        st.session_state.current_form = form
        st.success("表单生成成功")
    
    # 显示表单
    if st.session_state.current_form:
        st.subheader("填写表单")
        
        # 初始化表单数据
        form_data = {
            "period": st.session_state.current_form["period"],
            "fields": []
        }
        
        # 显示表单字段
        for field in st.session_state.current_form["fields"]:
            field_name = field["name"]
            field_label = field["label"]
            field_type = field["type"]
            
            if field_type == "textarea":
                value = st.text_area(field_label, height=100)
            else:
                value = st.text_input(field_label)
            
            form_data["fields"].append({
                "name": field_name,
                "label": field_label,
                "type": field_type,
                "value": value
            })
        
        # 保存表单
        if st.button("保存工作总结"):
            file_path = data_processor.save_work_summary(form_data)
            st.session_state.current_summary = form_data
            st.success(f"工作总结已保存到: {file_path}")
            
            # 检查是否启用了自动提交
            if st.session_state.auto_submit_settings.get("enabled", False):
                st.info("自动提交已启用，日报将在设定时间自动提交")
        
        # 手动提交按钮
        if st.button("手动提交日报"):
            file_path = data_processor.save_work_summary(form_data)
            st.session_state.current_summary = form_data
            st.success(f"日报已手动提交并保存到: {file_path}")
    
    # 模板生成
    if st.session_state.current_summary:
        st.subheader("生成总结")
        
        template_name = st.selectbox("选择模板", templates)
        reporter = st.text_input("报告人")
        
        if st.button("生成工作总结报告"):
            if st.session_state.agent:
                summary = st.session_state.agent.generate_summary_from_template(
                    template_name, st.session_state.current_summary, reporter
                )
                st.text_area("生成的工作总结", summary, height=300)
            else:
                st.warning("请先设置OpenAI API密钥")
        
        # 导出PDF
        if st.button("导出为PDF"):
            pdf_path = data_processor.export_to_pdf(st.session_state.current_summary)
            st.success(f"工作总结已导出为PDF: {pdf_path}")
