from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from typing import Dict, Optional, Any

from src.tools.form_generator import FormGenerator
from src.tools.data_processor import DataProcessor
from src.tools.template_manager import TemplateManager


class WorkSummaryAgent:
    """工作总结智能体"""
    
    def __init__(self, api_key: str):
        """
        初始化工作总结智能体
        
        Args:
            api_key: OpenAI API密钥
        """
        # 初始化工具
        self.form_generator = FormGenerator()
        self.data_processor = DataProcessor()
        self.template_manager = TemplateManager()
        
        # 初始化LLM
        self.llm = ChatOpenAI(
            api_key=api_key,
            model="gpt-3.5-turbo",
            temperature=0.7
        )
        
        # 初始化记忆
        self.memory = ConversationBufferMemory(
            return_messages=True,
            memory_key="chat_history"
        )
        
        # 初始化智能体
        self.agent_executor = self._create_agent()
    
    def _create_agent(self) -> AgentExecutor:
        """
        创建智能体执行器
        
        Returns:
            智能体执行器
        """
        # 定义系统提示
        system_prompt = (
            "你是一个专业的工作总结助手，帮助用户生成和管理工作总结。\n"  
            "你的功能包括：\n"
            "1. 生成工作总结表单（支持自定义时间范围）\n"
            "2. 生成今日日报表单\n"
            "3. 生成周报表单\n"
            "4. 生成月报表单\n"
            "5. 保存和加载工作总结数据\n"
            "6. 根据模板生成工作总结报告\n"
            "7. 导出工作总结为PDF格式\n"
            "\n"
            "请根据用户的请求，选择合适的工具来完成任务。\n"
            "当用户请求生成今天的总结或日报时，请使用generate_daily_form工具。\n"
            "当用户请求生成周报时，请使用generate_weekly_form工具。\n"
            "当用户请求生成月报时，请使用generate_monthly_form工具。"
        )
        
        # 创建提示模板
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        # 定义工具
        from langchain.tools import Tool
        
        tools = [
            Tool(
                name="generate_weekly_form",
                func=self.generate_weekly_form,
                description="生成周工作总结表单，接受start_date和end_date参数，格式为YYYY-MM-DD"
            ),
            Tool(
                name="generate_daily_form",
                func=self.generate_daily_form,
                description="生成今日日报表单，不需要参数"
            ),
            Tool(
                name="generate_monthly_form",
                func=self.generate_monthly_form,
                description="生成月报表单，接受start_date和end_date参数，格式为YYYY-MM-DD"
            ),
            Tool(
                name="save_work_summary",
                func=self.save_work_summary,
                description="保存工作总结数据，接受summary_data参数"
            ),
            Tool(
                name="generate_summary_from_template",
                func=self.generate_summary_from_template,
                description="使用模板生成工作总结，接受template_name、summary_data和reporter参数"
            ),
            Tool(
                name="export_to_pdf",
                func=self.export_to_pdf,
                description="导出工作总结为PDF，接受summary_data参数"
            ),
            Tool(
                name="list_templates",
                func=self.list_templates,
                description="列出所有可用模板，无参数"
            )
        ]
        
        # 创建工具调用智能体
        agent = create_tool_calling_agent(
            llm=self.llm,
            tools=tools,
            prompt=prompt
        )
        
        # 创建智能体执行器
        agent_executor = AgentExecutor(
            agent=agent,
            tools=tools,
            memory=self.memory,
            verbose=True
        )
        
        return agent_executor
    
    def generate_weekly_form(self, start_date: Optional[str] = None, end_date: Optional[str] = None) -> Dict:
        """
        生成周工作总结表单
        
        Args:
            start_date: 开始日期
            end_date: 结束日期
            
        Returns:
            表单数据
        """
        from datetime import datetime
        
        # 解析日期
        start_datetime = None
        end_datetime = None
        
        if start_date:
            try:
                start_datetime = datetime.strptime(start_date, "%Y-%m-%d")
            except:
                pass
        
        if end_date:
            try:
                end_datetime = datetime.strptime(end_date, "%Y-%m-%d")
            except:
                pass
        
        # 生成表单
        form = self.form_generator.generate_weekly_form(start_datetime, end_datetime)
        return form
    
    def generate_daily_form(self, *args, **kwargs) -> Dict:
        """
        生成今日日报表单
        
        Returns:
            表单数据
        """
        from datetime import datetime
        
        # 获取今天的日期
        today = datetime.now()
        
        # 生成表单 - 开始和结束日期都是今天
        form = self.form_generator.generate_weekly_form(today, today)
        
        # 更新表单标题为今日日报
        form["period"]["title"] = f"{today.strftime('%Y年%m月%d日')} 日报"
        
        # 调整表单字段，使其更适合日报
        daily_fields = [
            {
                "name": "completed_tasks",
                "label": "今日完成的工作",
                "type": "textarea",
                "placeholder": "请详细描述今日完成的主要工作内容..."
            },
            {
                "name": "in_progress_tasks",
                "label": "进行中的工作",
                "type": "textarea",
                "placeholder": "请描述目前正在进行的工作..."
            },
            {
                "name": "challenges",
                "label": "遇到的问题",
                "type": "textarea",
                "placeholder": "请描述今日工作中遇到的主要问题..."
            },
            {
                "name": "solutions",
                "label": "解决方法",
                "type": "textarea",
                "placeholder": "请描述针对问题采取的解决方法..."
            },
            {
                "name": "achievements",
                "label": "今日成果",
                "type": "textarea",
                "placeholder": "请描述今日的工作成果和贡献..."
            },
            {
                "name": "next_week_plans",
                "label": "明日计划",
                "type": "textarea",
                "placeholder": "请描述明日的工作计划..."
            },
            {
                "name": "feedback",
                "label": "反馈与建议",
                "type": "textarea",
                "placeholder": "请提供对工作流程或团队合作的反馈与建议..."
            }
        ]
        
        form["fields"] = daily_fields
        
        return form
    
    def generate_monthly_form(self, start_date: Optional[str] = None, end_date: Optional[str] = None) -> Dict:
        """
        生成月报表单
        
        Args:
            start_date: 开始日期
            end_date: 结束日期
            
        Returns:
            表单数据
        """
        from datetime import datetime, timedelta
        
        # 解析日期
        start_datetime = None
        end_datetime = None
        
        if start_date:
            try:
                start_datetime = datetime.strptime(start_date, "%Y-%m-%d")
            except:
                pass
        
        if end_date:
            try:
                end_datetime = datetime.strptime(end_date, "%Y-%m-%d")
            except:
                pass
        
        # 如果没有提供日期，默认使用当前月份
        if not start_datetime:
            today = datetime.now()
            start_datetime = today.replace(day=1)
        
        if not end_datetime:
            # 计算当月最后一天
            if start_datetime.month == 12:
                end_datetime = start_datetime.replace(year=start_datetime.year + 1, month=1, day=1) - timedelta(days=1)
            else:
                end_datetime = start_datetime.replace(month=start_datetime.month + 1, day=1) - timedelta(days=1)
        
        # 生成表单
        form = self.form_generator.generate_weekly_form(start_datetime, end_datetime)
        
        # 更新表单标题为月报
        form["period"]["title"] = f"{start_datetime.strftime('%Y年%m月')} 月报"
        
        # 调整表单字段，使其更适合月报
        monthly_fields = [
            {
                "name": "completed_tasks",
                "label": "本月完成的工作",
                "type": "textarea",
                "placeholder": "请详细描述本月完成的主要工作内容..."
            },
            {
                "name": "in_progress_tasks",
                "label": "进行中的工作",
                "type": "textarea",
                "placeholder": "请描述目前正在进行的工作..."
            },
            {
                "name": "challenges",
                "label": "遇到的问题",
                "type": "textarea",
                "placeholder": "请描述本月工作中遇到的主要问题..."
            },
            {
                "name": "solutions",
                "label": "解决方法",
                "type": "textarea",
                "placeholder": "请描述针对问题采取的解决方法..."
            },
            {
                "name": "achievements",
                "label": "本月成果",
                "type": "textarea",
                "placeholder": "请描述本月的工作成果和贡献..."
            },
            {
                "name": "next_week_plans",
                "label": "下月计划",
                "type": "textarea",
                "placeholder": "请描述下月的工作计划..."
            },
            {
                "name": "feedback",
                "label": "反馈与建议",
                "type": "textarea",
                "placeholder": "请提供对工作流程或团队合作的反馈与建议..."
            }
        ]
        
        form["fields"] = monthly_fields
        
        return form
    
    def save_work_summary(self, summary_data: Dict) -> str:
        """
        保存工作总结数据
        
        Args:
            summary_data: 工作总结数据
            
        Returns:
            保存结果
        """
        file_path = self.data_processor.save_work_summary(summary_data)
        return f"工作总结已保存到: {file_path}"
    
    def generate_summary_from_template(self, template_name: str, summary_data: Dict, reporter: str = "") -> str:
        """
        使用模板生成工作总结
        
        Args:
            template_name: 模板名称
            summary_data: 工作总结数据
            reporter: 报告人
            
        Returns:
            生成的工作总结
        """
        summary = self.template_manager.generate_summary_from_template(
            template_name, summary_data, reporter
        )
        return summary
    
    def export_to_pdf(self, summary_data: Dict) -> str:
        """
        导出工作总结为PDF
        
        Args:
            summary_data: 工作总结数据
            
        Returns:
            PDF文件路径
        """
        pdf_path = self.data_processor.export_to_pdf(summary_data)
        return f"工作总结已导出为PDF: {pdf_path}"
    
    def list_templates(self) -> list:
        """
        列出所有可用模板
        
        Returns:
            模板名称列表
        """
        templates = self.template_manager.list_templates()
        return templates
    
    def run(self, user_input: str) -> Dict[str, Any]:
        """
        运行智能体
        
        Args:
            user_input: 用户输入
            
        Returns:
            智能体的响应
        """
        try:
            result = self.agent_executor.invoke({
                "input": user_input
            })
            return result
        except Exception as e:
            return {
                "output": f"执行任务时出错: {str(e)}"
            }
