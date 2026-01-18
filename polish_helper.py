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

# polish_helper.py
"""
交互式润色辅助模块
支持对文章中特殊标记的部分进行AI润色
"""

import re
import os
from typing import List, Tuple
from llm_base import create_client

# 初始化LLM客户端（使用qwen-plus模型进行润色）
polish_client = create_client(
    model=os.getenv("POLISH_MODEL", "qwen-plus")
)


def find_polish_segments(text: str) -> List[Tuple[str, str, int, int]]:
    """
    查找文章中需要润色的片段

    格式支持：
    +++/润色提示
    第一行文字
    第二行文字
    /+++

    润色提示可选，如果没有提示则直接写：
    +++/
    需要润色的内容
    /+++

    Args:
        text: 文章内容

    Returns:
        List of (原文, 润色提示, 开始位置, 结束位置)
    """
    # 匹配 +++/提示\n内容\n/+++ 格式
    # 支持提示为空的情况
    pattern = r'\+\+\+/([^\n]*)\n(.*?)\n/\+\+\+'

    segments = []
    for match in re.finditer(pattern, text, re.DOTALL):
        polish_hint = match.group(1).strip() if match.group(1).strip() else None
        original_text = match.group(2).strip()
        start_pos = match.start()
        end_pos = match.end()

        segments.append((original_text, polish_hint, start_pos, end_pos))

    return segments


def polish_text(text: str, hint: str = None) -> str:
    """
    使用AI对文本进行润色

    Args:
        text: 需要润色的文本
        hint: 可选的润色提示

    Returns:
        润色后的文本
    """
    # 构建润色提示
    if hint:
        prompt = f"""请对以下内容进行润色优化。

润色要求：{hint}

注意事项：
1. 保持原文的核心意思不变
2. 直接返回润色后的内容，不要添加任何解释
3. 不要添加引号或其他标记

原文内容：
{text}"""
    else:
        prompt = f"""请对以下内容进行润色优化：

要求：
1. 使语言更加流畅自然
2. 保持原文的核心意思不变
3. 适当优化表达方式
4. 直接返回润色后的内容，不要添加任何解释

原文内容：
{text}"""

    try:
        # 使用统一的LLM客户端接口
        polished = polish_client.chat_completion(
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        # 去除可能的引号
        polished = polished.strip('"').strip("'").strip()
        return polished

    except Exception as e:
        print(f"❌ 润色失败: {e}")
        return text


def interactive_polish(text: str) -> str:
    """
    交互式润色文章中标记的部分

    Args:
        text: 原始文章内容

    Returns:
        润色后的文章内容
    """
    segments = find_polish_segments(text)

    if not segments:
        print("⚠️  未找到需要润色的内容")
        print("💡 使用以下格式标记需要润色的部分：")
        print("   +++/润色提示")
        print("   需要润色的内容")
        print("   /+++")
        return text

    print(f"\n📝 找到 {len(segments)} 处需要润色的内容\n")

    # 用于记录所有替换
    replacements = []

    for idx, (original, hint, start, end) in enumerate(segments, 1):
        print("=" * 60)
        print(f"【片段 {idx}/{len(segments)}】")
        print("-" * 60)
        print(f"原文：{original}")
        if hint:
            print(f"提示：{hint}")
        print("-" * 60)

        while True:
            # 执行润色
            print("🤖 正在润色...")
            polished = polish_text(original, hint)
            print(f"润色结果：{polished}")
            print("-" * 60)

            # 询问用户意见
            choice = input("选择操作 [y]接受 [r]重新润色 [s]跳过 [q]退出: ").strip().lower()

            if choice == 'y':
                # 接受润色结果
                replacements.append((start, end, polished))
                print("✅ 已接受此润色")
                break
            elif choice == 'r':
                # 重新润色（可以修改提示）
                new_hint = input("输入新的润色提示（直接回车使用原提示）: ").strip()
                if new_hint:
                    hint = new_hint
                print("🔄 重新润色中...")
                continue
            elif choice == 's':
                # 跳过此片段
                print("⏭️  跳过此片段")
                break
            elif choice == 'q':
                # 退出
                print("🚫 退出润色流程")
                if replacements:
                    apply = input("是否应用已接受的润色？[y/n]: ").strip().lower()
                    if apply == 'y':
                        return apply_replacements(text, replacements)
                return text
            else:
                print("⚠️  无效选择，请重新输入")

    # 应用所有接受的润色
    if replacements:
        print("\n" + "=" * 60)
        print(f"✅ 共接受 {len(replacements)} 处润色")
        result = apply_replacements(text, replacements)
        print("✅ 已应用所有润色")
        return result
    else:
        print("\n⚠️  未应用任何润色")
        return text


def apply_replacements(text: str, replacements: List[Tuple[int, int, str]]) -> str:
    """
    应用所有替换到原文

    Args:
        text: 原始文本
        replacements: [(start, end, replacement_text), ...]

    Returns:
        替换后的文本
    """
    # 按位置倒序排序，从后向前替换，避免位置偏移
    replacements = sorted(replacements, key=lambda x: x[0], reverse=True)

    result = text
    for start, end, replacement in replacements:
        result = result[:start] + replacement + result[end:]

    return result


def show_polish_example():
    """显示使用示例"""
    example = """
📖 交互式润色使用说明
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. 基本标记格式（支持多行）：
   +++/
   需要润色的内容
   可以有多行
   /+++

2. 带润色提示的格式：
   +++/使其更专业
   需要润色的内容
   支持多行文字
   /+++

   +++/改为口语化表达
   这个工具非常好用
   推荐大家试试
   /+++

   +++/增强感染力和说服力
   工具支持多种样式
   能够自动生成HTML
   /+++

3. 使用示例：

原文：
---
+++/增强说服力
这个工具非常好用，推荐大家试试。
它能够帮你快速完成排版工作。
/+++

运行后会：
- 显示原文和润色提示
- AI进行润色
- 显示润色结果
- 询问是否接受
- 如不满意可重新润色

4. 运行命令：
   python main.py --polish

5. 交互选项：
   [y] 接受润色 - 使用此润色结果
   [r] 重新润色 - 用新提示重新润色
   [s] 跳过 - 保持原文不变
   [q] 退出 - 退出润色流程

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    print(example)


if __name__ == "__main__":
    # 显示使用示例
    show_polish_example()
