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

# themes/creative.py - Creative主题（创意活泼风格）

from typing import Dict
from .base import Theme


class CreativeTheme(Theme):
    """创意主题 - 活泼新颖的创意风格"""

    COLORS = {
        "rainbow": {
            "name": "彩虹创意",
            "primary_color": "#ff6b6b",
            "secondary_color": "#4ecdc4",
            "tertiary_color": "#ffe66d",
            "quaternary_color": "#a8e6cf",
            "bg_color": "#fff9f0",
            "border_color": "#ffd7ba",
        },
        "sunset": {
            "name": "日落橙红",
            "primary_color": "#ff7e5f",
            "secondary_color": "#feb47b",
            "tertiary_color": "#ff6a88",
            "quaternary_color": "#ff9a9e",
            "bg_color": "#fff5f5",
            "border_color": "#ffd1dc",
        },
        "ocean": {
            "name": "海洋蓝绿",
            "primary_color": "#667eea",
            "secondary_color": "#764ba2",
            "tertiary_color": "#5ee7df",
            "quaternary_color": "#b490ca",
            "bg_color": "#f0f7ff",
            "border_color": "#c5d7f2",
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
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'rainbow'")
            actual_variant = "rainbow"
        return self.COLORS[actual_variant].copy(), actual_variant

    def render_h1(self, text: str, index: int) -> str:
        """创意风格的一级标题：居中 + 圆形数字 + 上下装饰线"""
        text = self._safe_text(text)
        if not text:
            return ""

        idx = f"{index:02d}"

        return f"""\
<section data-mpa-md-key="heading-1" data-mpa-template="t" style="margin: 50px 0 30px 0;text-align: center;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="display: inline-block;position: relative;padding: 0 30px;">
    <!-- 上装饰线 -->
    <section style="position: absolute;top: 20px;left: 0;right: 0;height: 2px;background: linear-gradient(to right, transparent 0%, {self.colors['secondary_color']} 20%, {self.colors['primary_color']} 50%, {self.colors['tertiary_color']} 80%, transparent 100%);"></section>

    <!-- 圆形数字 -->
    <section style="display: inline-block;margin: 0 auto 12px;position: relative;z-index: 2;">
      <section style="width: 56px;height: 56px;border-radius: 50%;background: linear-gradient(135deg, {self.colors['primary_color']} 0%, {self.colors['secondary_color']} 100%);display: flex;align-items: center;justify-content: center;box-shadow: 0 4px 15px rgba(0,0,0,0.15);border: 3px solid white;">
        <span style="font-size: 24px;font-weight: 700;color: white;font-family: 'Arial Black', sans-serif;">{idx}</span>
      </section>
    </section>

    <!-- 标题文字 -->
    <section style="font-size: 22px;font-weight: 700;background: linear-gradient(135deg, {self.colors['primary_color']}, {self.colors['secondary_color']});-webkit-background-clip: text;-webkit-text-fill-color: transparent;background-clip: text;line-height: 1.4;letter-spacing: 1px;position: relative;z-index: 1;">
      <p style="margin: 0;">{text}</p>
    </section>

    <!-- 下装饰线 -->
    <section style="margin-top: 12px;height: 3px;background: linear-gradient(to right, transparent 0%, {self.colors['tertiary_color']} 30%, {self.colors['quaternary_color']} 70%, transparent 100%);border-radius: 2px;"></section>
  </section>
</section>"""

    def render_h2(self, text: str) -> str:
        """创意风格的二级标题：左对齐 + 左侧彩色竖条 + 圆点装饰"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="heading-2" data-mpa-template="t" style="margin: 35px 0 25px 0;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="display: flex;align-items: center;">
    <!-- 左侧彩色竖条 -->
    <section style="position: relative;margin-right: 14px;">
      <section style="width: 4px;height: 32px;background: linear-gradient(to bottom, {self.colors['primary_color']}, {self.colors['secondary_color']});border-radius: 2px;"></section>
      <!-- 顶部圆点 -->
      <section style="position: absolute;top: -3px;left: -3px;width: 10px;height: 10px;background: {self.colors['tertiary_color']};border-radius: 50%;border: 2px solid white;box-shadow: 0 0 0 1px {self.colors['tertiary_color']};"></section>
      <!-- 底部圆点 -->
      <section style="position: absolute;bottom: -3px;left: -3px;width: 10px;height: 10px;background: {self.colors['quaternary_color']};border-radius: 50%;border: 2px solid white;box-shadow: 0 0 0 1px {self.colors['quaternary_color']};"></section>
    </section>

    <!-- 标题文字 -->
    <section style="flex: 1;">
      <section style="font-size: 18px;font-weight: 600;color: {self.colors['primary_color']};line-height: 1.3;padding: 4px 0;">
        <p style="margin: 0;">{text}</p>
      </section>
      <!-- 底部彩色虚线 -->
      <section style="margin-top: 6px;height: 2px;background: linear-gradient(to right, {self.colors['primary_color']} 0%, {self.colors['secondary_color']} 50%, {self.colors['tertiary_color']} 100%);opacity: 0.3;"></section>
    </section>
  </section>
</section>"""

    def render_quote(self, text: str) -> str:
        """创意风格的引用：彩色边框 + 气泡样式"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="blockquote" data-mpa-template="t" style="margin: 30px 0;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="position: relative;padding: 18px 24px;background: {self.colors['bg_color']};border-radius: 12px;border: 2px solid {self.colors['border_color']};box-shadow: 0 2px 12px rgba(0,0,0,0.08);">
    <!-- 左上角装饰 -->
    <section style="position: absolute;top: -8px;left: 16px;width: 16px;height: 16px;background: linear-gradient(135deg, {self.colors['primary_color']}, {self.colors['secondary_color']});border-radius: 50%;border: 2px solid white;"></section>
    <!-- 右下角装饰 -->
    <section style="position: absolute;bottom: -8px;right: 16px;width: 16px;height: 16px;background: linear-gradient(135deg, {self.colors['tertiary_color']}, {self.colors['quaternary_color']});border-radius: 50%;border: 2px solid white;"></section>

    <p style="margin: 0;font-size: 16px;color: #555;line-height: 1.8;font-style: italic;">{text}</p>
  </section>
</section>"""

    def render_intro(self, text: str) -> str:
        """创意风格的引言：彩色渐变背景 + 圆角"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="intro" style="margin: 30px 0 25px 0;padding: 24px 28px;background: linear-gradient(135deg, {self.colors['bg_color']} 0%, white 100%);border-radius: 16px;border-left: 5px solid {self.colors['primary_color']};box-shadow: 0 3px 15px rgba(0,0,0,0.08);font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;position: relative;overflow: hidden;">
  <!-- 右上角装饰圆 -->
  <section style="position: absolute;top: -20px;right: -20px;width: 80px;height: 80px;background: linear-gradient(135deg, {self.colors['tertiary_color']}, {self.colors['quaternary_color']});opacity: 0.1;border-radius: 50%;"></section>

  <p style="margin: 0;font-size: 17px;line-height: 1.8;color: #333;position: relative;z-index: 1;">{text}</p>
</section>"""

    def render_highlight(self, text: str) -> str:
        """创意风格的高亮：渐变背景 + 星星装饰"""
        text = self._safe_text(text)
        if not text:
            return ""

        return f"""\
<section data-mpa-md-key="text" style="margin: 20px 0;padding: 18px 22px;background: linear-gradient(to right, {self.colors['bg_color']}, white);border-radius: 10px;border: 2px dashed {self.colors['border_color']};font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;position: relative;">
  <!-- 左侧星星装饰 -->
  <svg width="16" height="16" viewBox="0 0 24 24" style="position: absolute;top: 12px;left: -8px;fill: {self.colors['tertiary_color']};">
    <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>
  </svg>

  <p style="margin: 0;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""

    def render_list_item(self, text: str, index: int) -> str:
        """创意风格的列表：彩色圆形序号"""
        text = self._safe_text(text)
        if not text:
            return ""

        # 根据序号选择不同的颜色
        colors = [
            self.colors['primary_color'],
            self.colors['secondary_color'],
            self.colors['tertiary_color'],
            self.colors['quaternary_color'],
        ]
        color = colors[(index - 1) % len(colors)]

        return f"""\
<section data-mpa-md-key="text" style="margin: 12px 0;display: flex;align-items: flex-start;font-family: -apple-system, system-ui, 'Helvetica Neue', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;">
  <section style="min-width: 28px;width: 28px;height: 28px;background: {color};color: white;display: flex;align-items: center;justify-content: center;border-radius: 50%;margin-right: 12px;margin-top: 2px;box-shadow: 0 2px 6px rgba(0,0,0,0.15);border: 2px solid white;">
    <span style="font-size: 13px;font-weight: 600;">{index}</span>
  </section>
  <p style="margin: 0;flex: 1;font-size: 17px;line-height: 1.6;color: #333;">{text}</p>
</section>"""
