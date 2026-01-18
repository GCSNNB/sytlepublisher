# SytlePublisher V2.0

AI驱动的公众号排版工具 - 让技术博客排版更加专业美观

## 功能特点

- 🤖 AI 智能分析文章结构，自动识别标题、段落、引用、列表等元素
- 🎨 6种主题风格，多种颜色变体可选
- ✨ 支持交互式 AI 润色功能
- 📱 完美适配公众号编辑器
- 🔧 支持 OpenAI 和通义千问两种 LLM

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`，并填入你的 API Key：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
LLM_PROVIDER=qwen  # 或 openai
QWEN_API_KEY=your-api-key-here
QWEN_MODEL=qwen-max
```

### 3. 准备文章

将你的文章内容放入 `input.txt` 文件中。

### 4. 生成排版

```bash
# 使用默认主题（随机）
python main.py

# 使用指定主题
python main.py --theme tech:ocean
python main.py --theme elegant:classic
python main.py --theme paper:notebook

# 仅渲染模式（使用缓存，不调用 AI）
python main.py --render_only --theme minimal:blue

# 查看所有可用主题
python main.py --list-themes
```

### 5. 使用生成的 HTML

打开 `output/output.html`，全选内容（Ctrl+A / Cmd+A），粘贴到公众号编辑器即可。

## 主题列表

### 1. Minimal 主题（极简风格）
- 颜色变体：default, blue
- 特点：简约清爽，适合专业技术文章

### 2. Business 主题（商务专业）
- 颜色变体：default, dark, green
- 特点：商务风格，适合企业技术博客

### 3. Creative 主题（创意活泼）
- 颜色变体：rainbow, sunset, ocean
- 特点：色彩丰富，适合创意类内容

### 4. Tech 主题（技术极客风格）
- 颜色变体：cyber, matrix, ocean, sunset
- 特点：代码感强烈，标题居左，配有 SVG 图标
- 适合：技术教程、开发笔记

### 5. Elegant 主题（优雅杂志风格）
- 颜色变体：classic, sapphire, emerald, ruby
- 特点：高端大气，标题居中，出版物风格
- 适合：深度技术文章、行业分析

### 6. Paper 主题（纸质笔记风格）
- 颜色变体：notebook, kraft, mint, lavender
- 特点：手写笔记感，带线条装饰，温暖亲切
- 适合：学习笔记、经验分享

## AI 润色功能

使用 `+++/` 和 `/+++` 标记需要润色的内容：

```
+++/让这段话更加通俗易懂
这里是需要润色的内容
支持多行文本
/+++
```

运行润色命令：

```bash
python main.py --polish
```

查看润色示例：

```bash
python main.py --polish-help
```

## 项目结构

```
.
├── main.py                 # 主程序入口
├── llm_client.py          # LLM 客户端（支持 OpenAI 和通义千问）
├── renderer.py            # HTML 渲染器
├── polish_helper.py       # AI 润色助手
├── input.txt              # 输入文章
├── requirements.txt       # 依赖列表
├── themes/                # 主题文件夹
│   ├── __init__.py
│   ├── base.py           # 主题基类
│   ├── minimal.py        # Minimal 主题
│   ├── business.py       # Business 主题
│   ├── creative.py       # Creative 主题
│   ├── tech.py           # Tech 主题（新）
│   ├── elegant.py        # Elegant 主题（新）
│   └── paper.py          # Paper 主题（新）
├── output/               # 输出文件夹
└── tests/                # 测试文件

```

## 注意事项

1. **API 密钥安全**：不要将 `.env` 文件提交到 git，已在 `.gitignore` 中忽略
2. **公众号兼容性**：所有主题都经过测试，确保样式在公众号编辑器中正常显示
3. **缓存使用**：使用 `--render_only` 可以快速切换主题，无需重新调用 AI
4. **列表符号**：原文中的 `•`、`-`、`✓` 等符号会被自动去除，避免重复显示

## 开发贡献

欢迎贡献新主题或改进现有功能！

### 添加新主题

1. 在 `themes/` 目录下创建新的主题文件
2. 继承 `Theme` 基类并实现所有抽象方法
3. 在 `themes/__init__.py` 中注册新主题
4. 添加颜色变体配置

参考 `themes/tech.py`、`themes/elegant.py` 或 `themes/paper.py` 的实现。

## 许可证

Apache-2.0 License

## 更新日志

### V2.0 (2026-01-18)
- ✨ 新增 Tech 主题（技术极客风格）
- ✨ 新增 Elegant 主题（优雅杂志风格）
- ✨ 新增 Paper 主题（纸质笔记风格）
- 🐛 修复列表符号重复显示问题
- 🔧 重构主题系统，支持更灵活的样式定制
- 📝 完善文档和使用说明

### V1.0
- 初始版本，支持基础排版功能
