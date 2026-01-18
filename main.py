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

# main.py
from structure_parser import analyze_article
from renderer import render_html, reset_counters
from themes import create_theme, list_themes, MINIMAL_VARIANTS
from polish_helper import interactive_polish, find_polish_segments, show_polish_example
import random
from datetime import datetime
import argparse


if __name__ == "__main__":
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='AI驱动的公众号排版工具')
    parser.add_argument('--render-only', action='store_true',
                        help='仅渲染模式，跳过AI分析，使用缓存的文章结构（如果存在）')
    parser.add_argument('--theme', type=str, default=None,
                        help='指定主题，格式: 主题名:颜色变体 (例: minimal:default, tech:ocean)')
    parser.add_argument('--list-themes', action='store_true',
                        help='列出所有可用的主题和颜色变体')
    parser.add_argument('--polish', action='store_true',
                        help='启用交互式润色模式，对 +++/...  /+++ 标记的内容进行AI润色')
    parser.add_argument('--polish-help', action='store_true',
                        help='显示润色功能使用说明')
    args = parser.parse_args()

    # 显示主题列表
    if args.list_themes:
        list_themes()
        exit(0)

    # 显示润色帮助
    if args.polish_help:
        show_polish_example()
        exit(0)

    # 解析主题参数
    if args.theme:
        if ':' in args.theme:
            theme_name, color_variant = args.theme.split(':', 1)
        else:
            theme_name = args.theme
            color_variant = None
        print(f"🎨 使用指定主题: {theme_name}" + (f":{color_variant}" if color_variant else ""))
    else:
        # 使用随机选择主题，每次运行自动切换
        theme_name = 'minimal'
        color_variant = random.choice(MINIMAL_VARIANTS)
        print(f"🎨 随机选择主题: {theme_name}:{color_variant}")

    # 创建主题实例
    theme = create_theme(theme_name, color_variant)
    reset_counters()  # 重置计数器

    # 从文件读取文章内容
    input_file = "input.txt"
    with open(input_file, "r", encoding="utf-8") as f:
        article = f.read()

    # 如果启用润色模式，先进行交互式润色
    if args.polish:
        segments = find_polish_segments(article)
        if segments:
            print(f"\n✨ 润色模式已启用")
            article = interactive_polish(article)

            # 将润色后的内容更新回 input.txt
            with open(input_file, "w", encoding="utf-8") as f:
                f.write(article)
            print(f"✅ 润色后的内容已保存到 {input_file}\n")
        else:
            print("\n⚠️  未找到需要润色的内容")
            print("💡 使用以下格式标记需要润色的部分：")
            print("   +++/润色提示")
            print("   需要润色的内容（支持多行）")
            print("   /+++")
            print("💡 运行 python main.py --polish-help 查看详细说明\n")
            exit(0)

    # 分析文章结构（仅渲染模式会使用缓存）
    blocks = analyze_article(article, use_cache=args.render_only)
    html_output = render_html(blocks, theme=theme)

    # 创建output文件夹（如果不存在）
    import os
    os.makedirs("output", exist_ok=True)

    # 生成带时间戳的文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"output_{timestamp}.html"
    output_path = os.path.join("output", output_filename)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_output)

    theme_display = f"{theme_name}:{color_variant}" if color_variant else theme_name
    print(f"✅ 排版完成，已生成 {output_path} (主题: {theme_display})")

    # 同时保存一份为 output.html（最新版本，方便快速访问）
    latest_path = "output/output.html"
    with open(latest_path, "w", encoding="utf-8") as f:
        f.write(html_output)
    print(f"📄 同时保存最新版本到 {latest_path}")
