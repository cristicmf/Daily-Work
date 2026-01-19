import json
import os
from datetime import datetime
from typing import Dict, Optional, Union
from fpdf import FPDF


class DataProcessor:
    """数据处理工具"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化数据处理器
        
        Args:
            data_dir: 数据存储目录
        """
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
    
    def save_work_summary(self, summary_data: Dict) -> str:
        """
        保存工作总结数据
        
        Args:
            summary_data: 工作总结数据
            
        Returns:
            保存文件的路径
        """
        # 生成文件名
        start_date = summary_data.get("period", {}).get("start_date", "")
        if start_date:
            filename = f"work_summary_{start_date.replace('-', '')}.json"
        else:
            filename = f"work_summary_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
        
        # 保存数据
        file_path = os.path.join(self.data_dir, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(summary_data, f, ensure_ascii=False, indent=2)
        
        return file_path
    
    def load_work_summary(self, file_path: str) -> Optional[Dict]:
        """
        加载工作总结数据
        
        Args:
            file_path: 文件路径
            
        Returns:
            工作总结数据
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"加载数据失败: {e}")
            return None
    
    def export_to_pdf(self, summary_data: Dict, output_path: Optional[str] = None) -> str:
        """
        导出工作总结为PDF
        
        Args:
            summary_data: 工作总结数据
            output_path: 输出路径
            
        Returns:
            PDF文件路径
        """
        # 创建PDF实例
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # 设置字体 - 使用fpdf默认字体
        pdf.set_font('Arial', '', 12)
        
        # 添加标题
        period = summary_data.get("period", {})
        title = period.get("title", "工作总结")
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, title, 0, 1, 'C')
        pdf.ln(10)
        
        # 添加内容
        pdf.set_font('Arial', '', 12)
        
        # 遍历字段
        fields = summary_data.get("fields", [])
        for field in fields:
            field_name = field.get("name", "")
            field_label = field.get("label", field_name)
            field_value = field.get("value", "")
            
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, field_label, 0, 1)
            pdf.set_font('Arial', '', 12)
            pdf.multi_cell(0, 10, field_value)
            pdf.ln(5)
        
        # 生成输出路径
        if not output_path:
            start_date = period.get("start_date", "")
            if start_date:
                output_path = os.path.join(self.data_dir, f"work_summary_{start_date.replace('-', '')}.pdf")
            else:
                output_path = os.path.join(self.data_dir, f"work_summary_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf")
        
        # 保存PDF
        pdf.output(output_path)
        return output_path
    
    def get_saved_summaries(self) -> list:
        """
        获取所有保存的工作总结
        
        Returns:
            工作总结文件列表
        """
        summaries = []
        
        for filename in os.listdir(self.data_dir):
            if filename.endswith(".json") and filename.startswith("work_summary_"):
                file_path = os.path.join(self.data_dir, filename)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        summaries.append({
                            "file_path": file_path,
                            "filename": filename,
                            "period": data.get("period", {}),
                            "created_at": os.path.getmtime(file_path)
                        })
                except Exception as e:
                    print(f"读取文件失败: {e}")
        
        # 按创建时间排序
        summaries.sort(key=lambda x: x["created_at"], reverse=True)
        return summaries
