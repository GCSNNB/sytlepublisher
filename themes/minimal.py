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

# themes/minimal.py - Minimal主题（极简风格）

from typing import Dict
from .base import Theme


class MinimalTheme(Theme):
    """极简主题 - 全新的简洁风格"""

    COLORS = {
        "default": {
            "name": "极简黑白",
            "primary_color": "#000000",
            "secondary_color": "#666666",
            "bg_color": "#f8f8f8",
            "border_color": "#e0e0e0",
        },
        "blue": {
            "name": "极简蓝",
            "primary_color": "#0066cc",
            "secondary_color": "#4d94ff",
            "bg_color": "#f0f6ff",
            "border_color": "#cce0ff",
        },
    }

    def _get_colors(self, variant: str):
        """获取颜色配置，带有fallback机制

        Returns:
            (colors_dict, actual_variant): 颜色配置字典和实际使用的变体名称
        """
        actual_variant = variant
        if not variant or variant not in self.COLORS:
            if variant:  # 只在提供了无效变体时才警告
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'default'")
            actual_variant = "default"
        return self.COLORS[actual_variant].copy(), actual_variant  # 返回副本和实际变体

    def render_h1(self, text: str, index: int) -> str:
        """极简风格的一级标题：左侧粗条 + 大号文字"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 40px 0 25px 0;display: flex;align-items: center;">
  <div style="width: 6px;height: 36px;background: {self.colors['primary_color']};margin-right: 16px;"></div>
  <h1 style="margin: 0;font-size: 28px;font-weight: 700;color: {self.colors['primary_color']};line-height: 1.2;">{text}</h1>
</section>"""

    def render_h2(self, text: str) -> str:
        """极简风格的二级标题：下划线样式"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 30px 0 20px 0;">
  <h2 style="margin: 0 0 8px 0;font-size: 20px;font-weight: 600;color: {self.colors['primary_color']};line-height: 1.3;">{text}</h2>
  <div style="width: 40px;height: 3px;background: {self.colors['primary_color']};"></div>
</section>"""

    def render_quote(self, text: str) -> str:
        """极简风格的引用：左边框 + 灰色背景"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 25px 0;padding: 16px 20px;background: {self.colors['bg_color']};border-left: 4px solid {self.colors['border_color']};color: {self.colors['secondary_color']};line-height: 1.8;">
  <p style="margin: 0;font-size: 16px;">{text}</p>
</section>"""

    def render_intro(self, text: str) -> str:
        """极简风格的引言：顶部边框"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 30px 0 25px 0;padding: 20px 0;border-top: 2px solid {self.colors['primary_color']};border-bottom: 2px solid {self.colors['primary_color']};">
  <p style="margin: 0;font-size: 17px;line-height: 1.8;color: #333;">{text}</p>
</section>"""

    def render_highlight(self, text: str) -> str:
        """极简风格的高亮：浅色背景"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 20px 0;padding: 16px;background: {self.colors['bg_color']};border-radius: 4px;">
  <p style="margin: 0;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""

    def render_list_item(self, text: str, index: int) -> str:
        """极简风格的列表：序号 + 文字"""
        text = self._safe_text(text)
        if not text:
            return ""
        return f"""\
<section style="margin: 8px 0;display: flex;align-items: flex-start;">
  <span style="min-width: 24px;color: {self.colors['secondary_color']};font-size: 16px;margin-right: 12px;">•</span>
  <p style="margin: 0;flex: 1;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""
