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

#!/usr/bin/env python3
"""
生成所有主题变体的HTML文件
用于一次性预览所有样式效果
"""

import os
from datetime import datetime
from structure_parser import analyze_article
from renderer import render_html, reset_counters
from themes import (
    create_theme,
    THEME_REGISTRY,
    MINIMAL_VARIANTS,
    BUSINESS_VARIANTS,
    CREATIVE_VARIANTS,
    TECH_VARIANTS,
    ELEGANT_VARIANTS,
    PAPER_VARIANTS
)

# 主题和变体的映射
THEME_VARIANTS = {
    "minimal": MINIMAL_VARIANTS,
    "business": BUSINESS_VARIANTS,
    "creative": CREATIVE_VARIANTS,
    "tech": TECH_VARIANTS,
    "elegant": ELEGANT_VARIANTS,
    "paper": PAPER_VARIANTS,
}


def generate_all_variants():
    """生成所有主题变体的HTML文件"""

    # 从文件读取文章内容
    input_file = "input.txt"
    print(f"📖 读取文章内容: {input_file}")

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            article = f.read()
    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 {input_file}")
        return

    # 分析文章结构（只需要分析一次）
    print("🤖 AI分析文章结构...")
    blocks = analyze_article(article, use_cache=True)

    # 创建output文件夹
    os.makedirs("output", exist_ok=True)

    # 创建带时间戳的子文件夹
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join("output", f"all_variants_{timestamp}")
    os.makedirs(output_dir, exist_ok=True)

    print(f"\n📁 输出目录: {output_dir}")
    print("=" * 60)

    total_count = 0
    success_count = 0

    # 遍历所有主题和变体
    for theme_name in THEME_REGISTRY.keys():
        variants = THEME_VARIANTS.get(theme_name, [])

        print(f"\n🎨 主题: {theme_name}")

        for variant in variants:
            try:
                # 创建主题实例
                theme = create_theme(theme_name, variant)
                reset_counters()

                # 渲染HTML
                html_output = render_html(blocks, theme=theme)

                # 生成文件名
                filename = f"{theme_name}_{variant}.html"
                filepath = os.path.join(output_dir, filename)

                # 保存文件
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(html_output)

                print(f"  ✓ {variant:12s} → {filename}")
                success_count += 1

            except Exception as e:
                print(f"  ✗ {variant:12s} → 错误: {e}")

            total_count += 1

    print("\n" + "=" * 60)
    print(f"✅ 完成！成功生成 {success_count}/{total_count} 个HTML文件")
    print(f"📂 输出位置: {output_dir}")
    print("\n💡 提示: 使用浏览器打开HTML文件查看效果")


if __name__ == "__main__":
    print("=" * 60)
    print("生成所有主题变体")
    print("=" * 60)
    generate_all_variants()
