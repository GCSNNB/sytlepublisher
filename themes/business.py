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

# themes/business.py - Business主题（商务专业风格）

from typing import Dict
from .base import Theme


class BusinessTheme(Theme):
    """商务主题 - 简洁专业的商务风格"""

    COLORS = {
        "default": {
            "name": "商务蓝",
            "primary_color": "#2c3e50",
            "secondary_color": "#3498db",
            "accent_color": "#e74c3c",
            "bg_color": "#ecf0f1",
            "border_color": "#bdc3c7",
        },
        "dark": {
            "name": "商务黑",
            "primary_color": "#1a1a1a",
            "secondary_color": "#34495e",
            "accent_color": "#e67e22",
            "bg_color": "#f5f5f5",
            "border_color": "#cccccc",
        },
        "green": {
            "name": "商务绿",
            "primary_color": "#27ae60",
            "secondary_color": "#16a085",
            "accent_color": "#f39c12",
            "bg_color": "#e8f5e9",
            "border_color": "#a5d6a7",
        },
    }

    def _get_colors(self, variant: str):
        """获取颜色配置，带有fallback机制

        Returns:
            (colors_dict, actual_variant): 颜色配置字典和实际使用的变体名称
        """
        actual_variant = variant
        if not variant or variant not in self.COLORS:
            if variant:
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'default'")
            actual_variant = "default"
        return self.COLORS[actual_variant].copy(), actual_variant

    def render_h1(self, text: str, index: int) -> str:
        """商务风格的一级标题：左侧粗线条 + 方形数字标识"""
        text = self._safe_text(text)
        if not text:
            return ""

        idx = f"{index:02d}"

        return f"""\
<section data-mpa-md-key="heading-1" data-mpa-template="t" style="margin: 50px 0 30px 0;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="display: flex;align-items: center;position: relative;">
    <section style="width: 6px;height: 48px;background: {self.colors['primary_color']};margin-right: 16px;border-radius: 3px;"></section>
    <section style="flex: 1;">
      <section style="display: flex;align-items: center;margin-bottom: 8px;">
        <section style="width: 42px;height: 42px;background: linear-gradient(135deg, {self.colors['secondary_color']} 0%, {self.colors['primary_color']} 100%);border-radius: 6px;display: flex;align-items: center;justify-content: center;margin-right: 12px;box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
          <span style="font-size: 20px;font-weight: 700;color: #ffffff;font-family: 'Arial Black', sans-serif;">{idx}</span>
        </section>
        <section style="font-size: 22px;font-weight: 700;color: {self.colors['primary_color']};line-height: 1.2;letter-spacing: 0.5px;">
          <p style="margin: 0;">{text}</p>
        </section>
      </section>
      <section style="height: 2px;background: linear-gradient(to right, {self.colors['secondary_color']} 0%, transparent 100%);width: 100%;"></section>
    </section>
  </section>
</section>"""

    def render_h2(self, text: str) -> str:
        """商务风格的二级标题：底部渐变底纹 + 左侧小图标"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="heading-2" data-mpa-template="t" style="margin: 35px 0 25px 0;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="position: relative;padding: 12px 16px;background: linear-gradient(to right, {self.colors['bg_color']} 0%, transparent 100%);">
    <section style="display: flex;align-items: center;">
      <svg width="20" height="20" viewBox="0 0 20 20" style="margin-right: 10px;">
        <rect x="0" y="0" width="8" height="8" fill="{self.colors['secondary_color']}" rx="2"/>
        <rect x="0" y="12" width="8" height="8" fill="{self.colors['accent_color']}" rx="2"/>
        <rect x="12" y="6" width="8" height="8" fill="{self.colors['secondary_color']}" rx="2"/>
      </svg>
      <span style="font-size: 18px;font-weight: 600;color: {self.colors['primary_color']};line-height: 1.3;">{text}</span>
    </section>
    <section style="position: absolute;bottom: 0;left: 0;right: 0;height: 3px;background: linear-gradient(to right, {self.colors['secondary_color']} 0%, {self.colors['accent_color']} 100%);"></section>
  </section>
</section>"""

    def render_quote(self, text: str) -> str:
        """商务风格的引用：左侧色块 + 灰色背景"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="blockquote" data-mpa-template="t" style="margin: 30px 0;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="display: flex;">
    <section style="width: 5px;background: {self.colors['secondary_color']};border-radius: 3px;margin-right: 16px;"></section>
    <section style="flex: 1;background: {self.colors['bg_color']};padding: 16px 20px;border-radius: 6px;border-left: 3px solid {self.colors['border_color']};">
      <p style="margin: 0;font-size: 16px;color: #555;line-height: 1.8;font-style: italic;">{text}</p>
    </section>
  </section>
</section>"""

    def render_intro(self, text: str) -> str:
        """商务风格的引言：上下边框 + 浅色背景"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="intro" style="margin: 30px 0 25px 0;padding: 20px 24px;background: {self.colors['bg_color']};border-top: 3px solid {self.colors['secondary_color']};border-bottom: 3px solid {self.colors['secondary_color']};border-radius: 4px;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <p style="margin: 0;font-size: 17px;line-height: 1.8;color: #333;">{text}</p>
</section>"""

    def render_highlight(self, text: str) -> str:
        """商务风格的高亮：左侧渐变条 + 浅色背景"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="text" style="margin: 20px 0;padding: 16px 20px;background: {self.colors['bg_color']};border-left: 4px solid {self.colors['accent_color']};border-radius: 4px;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <p style="margin: 0;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""

    def render_list_item(self, text: str, index: int) -> str:
        """商务风格的列表：方形序号"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="text" style="margin: 12px 0;display: flex;align-items: flex-start;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="min-width: 24px;width: 24px;height: 24px;background: {self.colors['secondary_color']};color: white;display: flex;align-items: center;justify-content: center;border-radius: 4px;margin-right: 12px;margin-top: 2px;">
    <span style="font-size: 12px;font-weight: 600;">{index}</span>
  </section>
  <p style="margin: 0;flex: 1;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""
