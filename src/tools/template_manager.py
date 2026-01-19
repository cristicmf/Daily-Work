import os
from typing import Dict, List, Optional


class TemplateManager:
    """工作总结模板管理器"""
    
    def __init__(self, template_dir: str = "src/templates"):
        """
        初始化模板管理器
        
        Args:
            template_dir: 模板存储目录
        """
        self.template_dir = template_dir
        os.makedirs(template_dir, exist_ok=True)
        
        # 创建默认模板
        self._create_default_template()
    
    def _create_default_template(self):
        """
        创建默认模板
        """
        default_template = {
            "name": "default",
            "title": "{period_title}",
            "structure": [
                {
                    "section": "工作完成情况",
                    "content": "{completed_tasks}"
                },
                {
                    "section": "进行中的工作",
                    "content": "{in_progress_tasks}"
                },
                {
                    "section": "遇到的挑战与解决方法",
                    "content": "【挑战】\n{challenges}\n\n【解决方法】\n{solutions}"
                },
                {
                    "section": "工作成果",
                    "content": "{achievements}"
                },
                {
                    "section": "下周计划",
                    "content": "{next_week_plans}"
                },
                {
                    "section": "反馈与建议",
                    "content": "{feedback}"
                }
            ],
            "footer": "\n\n报告人: {reporter}\n日期: {report_date}"
        }
        
        # 保存默认模板
        self.save_template(default_template)
    
    def save_template(self, template: Dict) -> str:
        """
        保存模板
        
        Args:
            template: 模板数据
            
        Returns:
            模板文件路径
        """
        template_name = template.get("name", "untitled")
        file_path = os.path.join(self.template_dir, f"{template_name}.json")
        
        import json
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(template, f, ensure_ascii=False, indent=2)
        
        return file_path
    
    def load_template(self, template_name: str) -> Optional[Dict]:
        """
        加载模板
        
        Args:
            template_name: 模板名称
            
        Returns:
            模板数据
        """
        file_path = os.path.join(self.template_dir, f"{template_name}.json")
        
        try:
            import json
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"加载模板失败: {e}")
            return None
    
    def list_templates(self) -> List[str]:
        """
        列出所有可用模板
        
        Returns:
            模板名称列表
        """
        templates = []
        
        for filename in os.listdir(self.template_dir):
            if filename.endswith(".json"):
                template_name = filename[:-5]  # 移除.json后缀
                templates.append(template_name)
        
        return templates
    
    def generate_summary_from_template(self, template_name: str, summary_data: Dict, reporter: str = "") -> str:
        """
        使用模板生成工作总结
        
        Args:
            template_name: 模板名称
            summary_data: 工作总结数据
            reporter: 报告人
            
        Returns:
            生成的工作总结文本
        """
        # 加载模板
        template = self.load_template(template_name)
        if not template:
            # 如果模板不存在，使用默认模板
            template = self.load_template("default")
        
        # 准备数据
        period = summary_data.get("period", {})
        period_title = period.get("title", "")
        
        # 提取字段值
        field_values = {}
        for field in summary_data.get("fields", []):
            field_name = field.get("name", "")
            field_value = field.get("value", "")
            field_values[field_name] = field_value
        
        # 生成标题
        title = template.get("title", "").format(
            period_title=period_title,
            **field_values
        )
        
        # 生成内容
        content_parts = [title, "\n" + "=" * len(title), "\n"]
        
        # 生成各个部分
        for section in template.get("structure", []):
            section_title = section.get("section", "")
            section_content = section.get("content", "").format(
                **field_values
            )
            
            content_parts.append(f"\n## {section_title}\n")
            content_parts.append(section_content)
        
        # 生成页脚
        from datetime import datetime
        report_date = datetime.now().strftime("%Y年%m月%d日")
        
        footer = template.get("footer", "").format(
            reporter=reporter,
            report_date=report_date,
            **field_values
        )
        content_parts.append(footer)
        
        # 组合所有内容
        return "".join(content_parts)
