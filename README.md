# Daily-Work 智能工作总结助手

一个基于LangChain框架和Streamlit的智能工作总结助手，帮助用户自动化生成和管理周工作总结。

## 功能特性

### 1. 工作总结表单生成
- **多类型表单**：支持生成日报、周报和月报表单
- **智能识别**：当用户输入"日报"、"周报"或"月报"时，自动识别并生成相应表单
- **自定义时间范围**：用户可以手动设置开始和结束日期，灵活适配不同的工作周期
- **结构化字段**：包含工作完成情况、进行中工作、遇到的挑战、解决方法、工作成果、未来计划、反馈与建议等完整字段

### 2. 数据收集和下载
- **本地数据存储**：将工作总结数据保存到本地，方便后续查询和管理
- **PDF导出功能**：支持将工作总结导出为PDF格式，便于打印和分享
- **历史记录管理**：可以查看和管理历史工作总结记录

### 3. 模板管理和生成
- **默认模板**：内置标准化的工作总结模板，确保报告格式规范
- **模板自定义**：支持创建和使用自定义模板，满足不同场景的需求
- **智能生成**：基于模板自动生成结构清晰、内容完整的工作总结

### 4. 智能体交互
- **自然语言交互**：使用LangChain和OpenAI API实现智能体，支持自然语言对话
- **任务自动化**：通过对话方式完成表单生成、数据保存、模板选择等任务
- **智能提示**：根据用户输入提供智能建议和操作指导

### 5. 用户界面
- **直观的Web界面**：使用Streamlit实现现代化的Web界面
- **响应式设计**：适配不同屏幕尺寸，提供良好的用户体验
- **功能分区**：左侧为配置和历史记录，右侧为对话界面和工具操作区

## 快速开始

### 1. 环境要求
- Python 3.8+
- OpenAI API密钥（用于智能体功能）

### 2. 安装方法

#### 步骤1：克隆项目
```bash
git clone https://github.com/cristicmf/Daily-Work.git
cd Daily-Work
```

#### 步骤2：安装依赖
```bash
pip install -r requirements.txt
```

#### 步骤3：配置环境变量
编辑 `.env` 文件，设置OpenAI API密钥：
```
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key

# Application Configuration
APP_NAME=Daily-Work Assistant
DEFAULT_SUMMARY_TEMPLATE=default
```

### 3. 运行应用
```bash
streamlit run app.py
```

应用启动后，在浏览器中访问生成的URL（默认：http://localhost:8501）。

## 使用指南

### 基本使用流程

#### 1. 生成工作总结表单
1. 在右侧工具区域选择开始和结束日期
2. 点击"生成周总结表单"按钮
3. 系统会生成包含所有必要字段的表单

#### 2. 填写工作内容
1. 在生成的表单中填写各个字段的内容
2. 包括工作完成情况、进行中工作、挑战与解决方法等
3. 确保填写完整、准确的信息

#### 3. 保存和生成总结
1. 填写完成后点击"保存工作总结"按钮
2. 选择一个合适的模板（默认模板或自定义模板）
3. 输入报告人姓名
4. 点击"生成工作总结报告"按钮

#### 4. 导出和分享
1. 查看生成的工作总结报告
2. 点击"导出为PDF"按钮将工作总结导出为PDF格式
3. 或者直接复制生成的文本内容进行分享

### 智能交互示例

在左侧对话区域，您可以使用自然语言与智能体交互：

**示例1：生成日报**
```
日报
```
或
```
今天的总结
```

**示例2：生成周报**
```
周报
```
或
```
本周总结
```

**示例3：生成月报**
```
月报
```
或
```
本月总结
```

**示例4：指定时间范围**
```
帮我生成2024年1月1日到2024年1月7日的工作总结表单
```

**示例5：生成总结**
```
使用默认模板生成工作总结，报告人是张三
```

**示例6：导出PDF**
```
将刚才的工作总结导出为PDF
```

## 项目结构

```
Daily-Work/
├── app.py              # 主应用程序入口（Streamlit界面）
├── config.py           # 配置管理
├── requirements.txt    # 依赖包管理
├── .env                # 环境变量配置
├── data/               # 数据存储目录
├── src/
│   ├── agent/          # 智能体核心逻辑
│   │   └── work_summary_agent.py
│   ├── tools/          # 工具类
│   │   ├── form_generator.py      # 表单生成工具
│   │   ├── data_processor.py      # 数据处理工具
│   │   └── template_manager.py    # 模板管理工具
│   └── templates/      # 模板存储目录
│       └── default.json            # 默认模板
```

## 核心功能模块

### 1. 表单生成器 (`src/tools/form_generator.py`)
- **功能**：生成工作总结表单，支持自定义时间范围
- **参数**：开始日期、结束日期
- **返回值**：包含表单字段的字典

### 2. 数据处理器 (`src/tools/data_processor.py`)
- **功能**：处理工作总结数据，包括保存、加载和导出
- **方法**：
  - `save_work_summary()`: 保存工作总结数据
  - `load_work_summary()`: 加载工作总结数据
  - `export_to_pdf()`: 导出工作总结为PDF
  - `get_saved_summaries()`: 获取所有保存的工作总结

### 3. 模板管理器 (`src/tools/template_manager.py`)
- **功能**：管理和使用工作总结模板
- **方法**：
  - `save_template()`: 保存模板
  - `load_template()`: 加载模板
  - `list_templates()`: 列出所有可用模板
  - `generate_summary_from_template()`: 使用模板生成工作总结

### 4. 工作总结智能体 (`src/agent/work_summary_agent.py`)
- **功能**：使用LangChain和OpenAI API实现智能体，支持自然语言交互
- **智能识别**：当用户输入"日报"、"周报"或"月报"时，自动识别并生成相应表单
- **方法**：
  - `generate_weekly_form()`: 生成周工作总结表单
  - `generate_daily_form()`: 生成今日日报表单
  - `generate_monthly_form()`: 生成月报表单
  - `save_work_summary()`: 保存工作总结数据
  - `generate_summary_from_template()`: 使用模板生成工作总结
  - `export_to_pdf()`: 导出工作总结为PDF
  - `list_templates()`: 列出所有可用模板
  - `run()`: 运行智能体，处理用户输入

## 配置说明

### 环境变量配置 (`/.env`)

| 配置项 | 说明 | 默认值 |
|-------|------|-------|
| OPENAI_API_KEY | OpenAI API密钥 | your_openai_api_key |
| APP_NAME | 应用名称 | Daily-Work Assistant |
| DEFAULT_SUMMARY_TEMPLATE | 默认总结模板 | default |
| EMAIL_SMTP_SERVER | 邮件SMTP服务器（可选） | smtp.example.com |
| EMAIL_PORT | 邮件端口（可选） | 587 |
| EMAIL_USERNAME | 邮件用户名（可选） | your_email@example.com |
| EMAIL_PASSWORD | 邮件密码（可选） | your_email_password |

### 依赖包配置 (`/requirements.txt`)

```
langchain
langchain-openai
python-dotenv
pydantic
pydantic-settings
streamlit
fpdf
requests
```

## 常见问题

### 1. 智能体功能无法使用
- **原因**：可能是OpenAI API密钥未正确设置
- **解决方法**：在`.env`文件中设置有效的OpenAI API密钥，或在应用界面侧边栏中输入

### 2. PDF导出失败
- **原因**：可能是fpdf库未正确安装或中文字体缺失
- **解决方法**：确保fpdf库已安装，并在系统中安装中文字体

### 3. 应用启动缓慢
- **原因**：可能是首次启动时需要加载大量依赖
- **解决方法**：等待应用完全启动，后续启动会更快

### 4. 模板生成内容不准确
- **原因**：可能是模板设置不当或输入数据不完整
- **解决方法**：检查模板配置，确保输入数据完整准确

## 高级功能

### 1. 自定义模板

1. 在 `src/templates/` 目录下创建新的模板文件（JSON格式）
2. 模板结构示例：

```json
{
  "name": "custom",
  "title": "{period_title}",
  "structure": [
    {
      "section": "工作完成情况",
      "content": "{completed_tasks}"
    },
    {
      "section": "下周计划",
      "content": "{next_week_plans}"
    }
  ],
  "footer": "\n\n报告人: {reporter}\n日期: {report_date}"
}
```

3. 在应用中选择使用自定义模板

### 2. 批量处理

- **批量生成**：可以通过智能体一次性生成多个时间段的工作总结
- **批量导出**：可以将多个工作总结批量导出为PDF

### 3. 集成邮件功能

- 配置`.env`文件中的邮件相关参数
- 使用智能体发送工作总结邮件给指定收件人

## 技术栈

- **前端**：Streamlit
- **后端**：Python, LangChain
- **AI**：OpenAI API
- **数据处理**：JSON, PDF
- **依赖管理**：pip

## 许可证

本项目采用MIT许可证。

## 贡献

欢迎提交Issue和Pull Request，共同改进项目。

## 联系我们

如有问题或建议，请通过GitHub Issues与我们联系。

---

**版本**：1.0.0
**最后更新**：2026年1月19日
