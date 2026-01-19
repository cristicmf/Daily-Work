from datetime import datetime, timedelta
from typing import Dict, Optional


class FormGenerator:
    """工作总结表单生成器"""
    
    @staticmethod
    def generate_weekly_form(start_date: Optional[datetime] = None, end_date: Optional[datetime] = None) -> Dict:
        """
        生成周工作总结表单
        
        Args:
            start_date: 开始日期
            end_date: 结束日期
            
        Returns:
            包含表单字段的字典
        """
        # 如果没有提供日期，默认使用上周
        if not start_date:
            today = datetime.now()
            start_date = today - timedelta(days=today.weekday() + 7)
        
        if not end_date:
            end_date = start_date + timedelta(days=6)
        
        form = {
            "period": {
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "title": f"{start_date.strftime('%Y年%m月%d日')} - {end_date.strftime('%Y年%m月%d日')} 工作总结"
            },
            "fields": [
                {
                    "name": "completed_tasks",
                    "label": "本周完成的工作",
                    "type": "textarea",
                    "placeholder": "请详细描述本周完成的主要工作内容..."
                },
                {
                    "name": "in_progress_tasks",
                    "label": "进行中的工作",
                    "type": "textarea",
                    "placeholder": "请描述目前正在进行的工作..."
                },
                {
                    "name": "challenges",
                    "label": "遇到的挑战",
                    "type": "textarea",
                    "placeholder": "请描述本周工作中遇到的主要挑战..."
                },
                {
                    "name": "solutions",
                    "label": "解决方法",
                    "type": "textarea",
                    "placeholder": "请描述针对挑战采取的解决方法..."
                },
                {
                    "name": "next_week_plans",
                    "label": "下周计划",
                    "type": "textarea",
                    "placeholder": "请描述下周的工作计划..."
                },
                {
                    "name": "achievements",
                    "label": "工作成果",
                    "type": "textarea",
                    "placeholder": "请描述本周的工作成果和贡献..."
                },
                {
                    "name": "feedback",
                    "label": "反馈与建议",
                    "type": "textarea",
                    "placeholder": "请提供对工作流程或团队合作的反馈与建议..."
                }
            ]
        }
        
        return form
    
    @staticmethod
    def generate_custom_form(fields: list, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None) -> Dict:
        """
        生成自定义工作总结表单
        
        Args:
            fields: 自定义字段列表
            start_date: 开始日期
            end_date: 结束日期
            
        Returns:
            包含自定义表单字段的字典
        """
        # 如果没有提供日期，默认使用上周
        if not start_date:
            today = datetime.now()
            start_date = today - timedelta(days=today.weekday() + 7)
        
        if not end_date:
            end_date = start_date + timedelta(days=6)
        
        form = {
            "period": {
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "title": f"{start_date.strftime('%Y年%m月%d日')} - {end_date.strftime('%Y年%m月%d日')} 工作总结"
            },
            "fields": fields
        }
        
        return form
