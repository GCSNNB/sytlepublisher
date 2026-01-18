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

# themes/__init__.py - 主题系统入口

from .base import Theme
from .minimal import MinimalTheme
from .business import BusinessTheme
from .creative import CreativeTheme
from .tech import TechTheme
from .elegant import ElegantTheme
from .paper import PaperTheme

# 主题注册表
THEME_REGISTRY = {
    "minimal": MinimalTheme,
    "business": BusinessTheme,
    "creative": CreativeTheme,
    "tech": TechTheme,
    "elegant": ElegantTheme,
    "paper": PaperTheme,
}

# 颜色变体列表
MINIMAL_VARIANTS = ["default", "blue"]
BUSINESS_VARIANTS = ["default", "dark", "green"]
CREATIVE_VARIANTS = ["rainbow", "sunset", "ocean"]
TECH_VARIANTS = ["cyber", "matrix", "ocean", "sunset"]
ELEGANT_VARIANTS = ["classic", "sapphire", "emerald", "ruby"]
PAPER_VARIANTS = ["notebook", "kraft", "mint", "lavender"]


def create_theme(theme_name: str, color_variant: str = None) -> Theme:
    """
    创建主题实例

    Args:
        theme_name: 主题名称 (minimal, business, creative, tech, elegant, paper)
        color_variant: 颜色变体

    Returns:
        主题实例
    """
    if theme_name not in THEME_REGISTRY:
        print(f"⚠️  主题 '{theme_name}' 不存在，使用默认主题 'minimal'")
        theme_name = "minimal"

    theme_class = THEME_REGISTRY[theme_name]

    # 如果没有指定颜色变体，使用默认值
    if color_variant is None:
        if theme_name == "minimal":
            color_variant = "default"
        elif theme_name == "business":
            color_variant = "default"
        elif theme_name == "creative":
            color_variant = "rainbow"
        elif theme_name == "tech":
            color_variant = "ocean"
        elif theme_name == "elegant":
            color_variant = "classic"
        elif theme_name == "paper":
            color_variant = "notebook"

    return theme_class(color_variant)


def list_themes():
    """列出所有可用的主题和变体"""
    print("\n📚 可用主题列表：")
    print("=" * 60)

    print("\n1. Minimal 主题（极简风格）")
    print("   颜色变体：")
    for variant in MINIMAL_VARIANTS:
        colors = MinimalTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n2. Business 主题（商务专业）")
    print("   颜色变体：")
    for variant in BUSINESS_VARIANTS:
        colors = BusinessTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n3. Creative 主题（创意活泼）")
    print("   颜色变体：")
    for variant in CREATIVE_VARIANTS:
        colors = CreativeTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n4. Tech 主题（技术极客风格）")
    print("   颜色变体：")
    for variant in TECH_VARIANTS:
        colors = TechTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n5. Elegant 主题（优雅杂志风格）")
    print("   颜色变体：")
    for variant in ELEGANT_VARIANTS:
        colors = ElegantTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n6. Paper 主题（纸质笔记风格）")
    print("   颜色变体：")
    for variant in PAPER_VARIANTS:
        colors = PaperTheme.COLORS[variant]
        print(f"     • {variant} - {colors['name']}")

    print("\n" + "=" * 60)
    print("\n使用示例：")
    print("  python main.py --theme minimal:default")
    print("  python main.py --theme tech:ocean")
    print("  python main.py --theme elegant:classic")
    print("  python main.py --theme paper:notebook")


# 导出所有公共接口
__all__ = [
    'Theme',
    'MinimalTheme',
    'BusinessTheme',
    'CreativeTheme',
    'TechTheme',
    'ElegantTheme',
    'PaperTheme',
    'THEME_REGISTRY',
    'MINIMAL_VARIANTS',
    'BUSINESS_VARIANTS',
    'CREATIVE_VARIANTS',
    'TECH_VARIANTS',
    'ELEGANT_VARIANTS',
    'PAPER_VARIANTS',
    'create_theme',
    'list_themes',
]
