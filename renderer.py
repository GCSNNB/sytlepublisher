# -*- coding: utf-8 -*-
"""
Copyright 2026 Bryce

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

Author: Bryce
Project: StylePublisher
GitHub: https://github.com/GCSNNB/sytlepublisher
"""

# renderer.py - 支持面向对象主题系统的渲染器
import html
import re
from themes import Theme, create_theme


def merge_intro_blocks(blocks: list) -> list:
    """
    规则：
    1. intro 只能出现在第一个 h2 之前
    2. h2 之后的 intro 自动降级为 paragraph
    3. 只合并 h1 之后、第一个 h2 之前连续的 intro
    """
    if not blocks:
        return blocks

    # 找 h1 和第一个 h2
    h1_index = -1
    first_h2_index = len(blocks)

    for i, block in enumerate(blocks):
        if block.get("type") == "h1" and h1_index == -1:
            h1_index = i
        elif block.get("type") == "h2":
            first_h2_index = i
            break

    # intro 合并起点：h1 之后，否则从 0 开始
    start_index = h1_index + 1 if h1_index != -1 else 0

    intro_blocks = []
    first_non_intro_index = start_index

    # 只在第一个 h2 之前找 intro
    for i in range(start_index, first_h2_index):
        if blocks[i].get("type") == "intro":
            intro_blocks.append(blocks[i])
        else:
            first_non_intro_index = i
            break
    else:
        first_non_intro_index = first_h2_index

    # h2 之后的 intro 全部降级为 paragraph
    for i in range(first_h2_index, len(blocks)):
        if blocks[i].get("type") == "intro":
            blocks[i]["type"] = "paragraph"

    # 不需要合并
    if len(intro_blocks) <= 1:
        return blocks

    # 合并 intro 内容
    merged_text_parts = []
    for intro in intro_blocks:
        text = intro.get("text") or intro.get("content") or ""
        if text:
            merged_text_parts.append(text.strip())

    merged_intro = {
        "type": "intro",
        "text": "\n\n".join(merged_text_parts)
    }

    result = []

    # h1 之前
    if h1_index > 0:
        result.extend(blocks[:h1_index])

    # h1 本身
    if h1_index != -1:
        result.append(blocks[h1_index])

    # 合并后的 intro
    result.append(merged_intro)

    # intro 之后，到结尾
    result.extend(blocks[first_non_intro_index:])

    return result

def render_html(blocks: list, theme: Theme) -> str:
    """
    渲染HTML

    Args:
        blocks: 文章块列表
        theme: 主题实例

    Returns:
        完整的HTML字符串
    """
    # 合并开头的多个intro块
    blocks = merge_intro_blocks(blocks)

    body = "\n".join(render_block(b, theme) for b in blocks)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>公众号排版</title>
  <style>
    body {{
      margin: 0;
      padding: 0;
      background: #fff;
      display: flex;
      justify-content: center;
    }}
    #js_content {{
      max-width: 677px;
      width: 100%;
      padding: 20px 16px;
      box-sizing: border-box;
      font-family: Optima-Regular, PingFangTC-light, -apple-system, system-ui, "Helvetica Neue", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei UI", "Microsoft YaHei", Arial, sans-serif;
      font-size: 17px;
      color: rgb(51, 51, 51);
      letter-spacing: 0.5px;
      line-height: 1.6em;
    }}
  </style>
</head>
<body>
<div id="js_content">
{body}
</div>
</body>
</html>
"""


def get_block_text(block: dict) -> str:
    """
    从 LLM block 中安全提取文本，并去掉 Markdown 符号（如 #、##、- 等）
    """
    text = ""

    if "text" in block and isinstance(block["text"], str):
        text = block["text"]
    elif "content" in block and isinstance(block["content"], str):
        text = block["content"]
    elif "items" in block and isinstance(block["items"], list):
        text = "\n".join(str(i) for i in block["items"])
    else:
        return ""

    return text


H1_COUNTER = 0


def remove_heading_number(text: str) -> str:
    """
    去除标题中的数字前缀

    支持格式:
    - "01 标题" → "标题"
    - "1. 标题" → "标题"
    - "1、标题" → "标题"
    - "一、标题" → "标题"
    - "第一章 标题" → "标题"

    Args:
        text: 标题文本

    Returns:
        去除数字后的标题文本
    """
    if not text:
        return ""

    # 去除 "第一章", "第1章" 等格式（先处理，因为更复杂）
    text = re.sub(r'^\s*第\s*[\d一二三四五六七八九十百千万]+\s*[章节部回]\s*', '', text)

    # 去除 "一、", "二、" 等中文数字格式
    text = re.sub(r'^\s*[一二三四五六七八九十百千万]+[、．.]\s*', '', text)

    # 去除 "01 ", "1. ", "1、", "1．" 等格式（最常见的）
    text = re.sub(r'^\s*\d+[、．.\s]+', '', text)

    # 如果去除后为空，返回空字符串
    result = text.strip()
    return result


def render_block(block: dict, theme: Theme) -> str:
    """
    渲染单个内容块

    Args:
        block: 内容块字典
        theme: 主题实例

    Returns:
        HTML字符串
    """
    global H1_COUNTER

    t = block.get("type", "paragraph")
    raw_text = get_block_text(block)
    text = html.escape(raw_text)
    
    # 处理换行
    text = text.replace('\n', '<br>')

    # 处理粗体
    text = re.sub(r'\*\*([\s\S]*?)\*\*', r'<strong>\1</strong>', text)

    # 去掉列表符号（- 或 * 或 • 或 ✓ 等开头）
    text = re.sub(r'^[\s\u3000\ufeff\u00A0]*[-\u2013\u2014\uFF0D•*+✓✔️✅][\s\u3000\u00A0]*', '', text, flags=re.MULTILINE)
    
     # 去掉 Markdown 标题符号（# 开头）
    text = re.sub(r'^\s*#{1,6}\s*', '', text, flags=re.MULTILINE)

    # 去掉多余空行
    text = re.sub(r'\n{3,}', '\n\n', text.strip())


    # 处理行内代码（反引号）
    text = re.sub(
        r'`([^`]+)`',
        r'<code style="padding: 2px 6px; background: rgba(0, 0, 0, 0.06); border-radius: 3px; font-family: Consolas, Monaco, \'Courier New\', monospace; font-size: 0.9em; color: #c7254e;">\1</code>',
        text
    )

    # —— 文章标题（h1） ——
    if t == "h1":
        # h1是文章标题，使用特殊样式，不计数
        return f'<section data-mpa-md-key="heading-title" style="margin: 40px 0 30px 0;text-align: center;"><h1 style="margin: 0;font-size: 32px;font-weight: 700;color: #1a1a1a;line-height: 1.3;letter-spacing: 1px;">{text}</h1></section>'

    # —— 一级标题（h2 → render_h1） ——
    if t == "h2":
        H1_COUNTER += 1
        # 去除原文中可能存在的数字前缀，避免与theme的数字标识重复
        clean_text = remove_heading_number(text)
        return theme.render_h1(clean_text, H1_COUNTER)

    # —— 二级标题（h3 → render_h2） ——
    if t == "h3":
        # 去除原文中可能存在的数字前缀
        clean_text = remove_heading_number(text)
        return theme.render_h2(clean_text)

    # —— 引用块 ——
    if t == "quote":
        return theme.render_quote(text)

    # —— 分割线 ——
    if t == "hr":
        return '<section data-mpa-md-key="text" style="margin: 30px 0;"><hr style="border-style: solid;border-width: 1px 0px 0px;border-color: rgba(0, 0, 0, 0.1);transform-origin: 0px 0px;transform: scale(1, 0.5);" /></section>'

    # —— 文章引言 ——
    if t == "intro":
        # 将段落分隔符（\n\n）转换为 <br><br> 以保持段落间距
        text = text.replace('\n\n', '<br><br>')
        # 将单个换行符转换为空格（避免意外换行）
        text = text.replace('\n', ' ')
        return theme.render_intro(text)

    # —— 普通段落 ——
    if t == "paragraph":
        return f'<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="font-size: 17px;margin-bottom: 20px;color: rgb(51, 51, 51);margin-top: 0px;letter-spacing: 0.5px;font-family: Optima-Regular, PingFangTC-light;line-height: 1.6em;"><p style="line-height: 1.6em;margin: 0;">{text}</p></section>'

    # —— 高亮 ——
    if t == "highlight":
        return theme.render_highlight(text)

    # —— 列表 ——
    if t == "list":
        items_raw = [item.strip() for item in raw_text.split('\n') if item.strip()]
        result_sections = []

        for idx, item in enumerate(items_raw, 1):
            # HTML转义
            escaped = html.escape(item)
            # 处理粗体
            processed = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', escaped)
            # 去掉列表符号（- 或 * 或 • 或 ✓ 等开头）
            processed = re.sub(r'^[\s\u3000\ufeff\u00A0]*[-\u2013\u2014\uFF0D•*+✓✔️✅][\s\u3000\u00A0]*', '', processed, flags=re.MULTILINE)
    
            # 处理行内代码
            processed = re.sub(
                r'`([^`]+)`',
                r'<code style="padding: 2px 6px; background: rgba(0, 0, 0, 0.06); border-radius: 3px; font-family: Consolas, Monaco, \'Courier New\', monospace; font-size: 0.9em; color: #c7254e;">\1</code>',
                processed
            )

            processed = remove_heading_number(processed)

            section = theme.render_list_item(processed, idx)
            result_sections.append(section)

        return '\n'.join(result_sections)

    # —— 代码块 ——
    if t == "code":
        # 去掉```和语言标识
        code_text = re.sub(r'^```[\w]*\n?', '', raw_text)
        code_text = re.sub(r'\n?```$', '', code_text)
        code_text = code_text.strip()

        # HTML转义但保留换行
        escaped_code = html.escape(code_text)

        return f'<section data-mpa-md-key="code" style="margin: 20px 0;background: #f6f8fa;border-radius: 6px;padding: 16px;overflow-x: auto;"><pre style="margin: 0;font-family: Consolas, Monaco, \'Courier New\', monospace;font-size: 14px;line-height: 1.6;color: #24292e;white-space: pre;word-wrap: normal;">{escaped_code}</pre></section>'

    # 兜底
    return f'<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="font-size: 17px;margin-bottom: 25px;color: rgb(51, 51, 51);margin-top: 0px;letter-spacing: 0.5px;font-family: Optima-Regular, PingFangTC-light;line-height: 1.75em;"><p style="line-height: 1.75em;margin: 0;">{text}</p></section>'


def reset_counters():
    """重置全局计数器（用于测试或多次渲染）"""
    global H1_COUNTER
    H1_COUNTER = 0
