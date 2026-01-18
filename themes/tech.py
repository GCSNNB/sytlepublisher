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

# themes/tech.py - Tech主题（技术极客风格）

from typing import Dict
from .base import Theme


class TechTheme(Theme):
    """技术极客主题 - 代码感强烈的现代科技风格，标题居左"""

    COLORS = {
        "cyber": {
            "name": "赛博朋克",
            "primary_color": "rgb(0, 255, 255)",
            "secondary_color": "rgb(255, 0, 255)",
            "accent_color": "rgb(0, 255, 127)",
            "bg_color_1": "rgb(15, 23, 42)",
            "bg_color_2": "rgb(30, 41, 59)",
            "bg_color_3": "rgb(241, 245, 249)",
            "text_color": "rgb(226, 232, 240)",
            "border_color": "rgb(100, 116, 139)",
        },
        "matrix": {
            "name": "黑客帝国",
            "primary_color": "rgb(0, 255, 65)",
            "secondary_color": "rgb(0, 200, 50)",
            "accent_color": "rgb(0, 150, 40)",
            "bg_color_1": "rgb(0, 20, 10)",
            "bg_color_2": "rgb(10, 30, 15)",
            "bg_color_3": "rgb(240, 253, 244)",
            "text_color": "rgb(187, 247, 208)",
            "border_color": "rgb(34, 197, 94)",
        },
        "ocean": {
            "name": "深海科技",
            "primary_color": "rgb(14, 165, 233)",
            "secondary_color": "rgb(8, 145, 178)",
            "accent_color": "rgb(6, 182, 212)",
            "bg_color_1": "rgb(224, 242, 254)",
            "bg_color_2": "rgb(186, 230, 253)",
            "bg_color_3": "rgb(240, 249, 255)",
            "text_color": "rgb(12, 74, 110)",
            "border_color": "rgb(56, 189, 248)",
        },
        "sunset": {
            "name": "日落代码",
            "primary_color": "rgb(251, 146, 60)",
            "secondary_color": "rgb(239, 68, 68)",
            "accent_color": "rgb(251, 191, 36)",
            "bg_color_1": "rgb(255, 251, 235)",
            "bg_color_2": "rgb(254, 243, 199)",
            "bg_color_3": "rgb(254, 252, 232)",
            "text_color": "rgb(120, 53, 15)",
            "border_color": "rgb(253, 186, 116)",
        },
    }

    def _get_colors(self, variant: str):
        actual_variant = variant
        if not variant or variant not in self.COLORS:
            if variant:
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'ocean'")
            actual_variant = "ocean"
        return self.COLORS[actual_variant].copy(), actual_variant

    def _get_code_icon_svg(self) -> str:
        """获取代码图标SVG"""
        return f'''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M8 6L2 12L8 18" stroke="{self.colors['primary_color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M16 6L22 12L16 18" stroke="{self.colors['primary_color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>'''

    def _get_terminal_icon_svg(self) -> str:
        """获取终端图标SVG"""
        return f'''<svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M2 6L8 12L2 18" stroke="{self.colors['accent_color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <line x1="10" y1="18" x2="18" y2="18" stroke="{self.colors['accent_color']}" stroke-width="2" stroke-linecap="round"/>
        </svg>'''

    def _get_chip_icon_svg(self) -> str:
        """获取芯片图标SVG"""
        return f'''<svg width="18" height="18" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="7" y="7" width="10" height="10" rx="1" stroke="{self.colors['primary_color']}" stroke-width="2"/>
            <path d="M9 2V7M15 2V7M9 17V22M15 17V22M2 9H7M2 15H7M17 9H22M17 15H22" stroke="{self.colors['primary_color']}" stroke-width="1.5" stroke-linecap="round"/>
        </svg>'''

    def render_h1(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        code_icon = self._get_code_icon_svg()

        return f'''<section data-mpa-md-key="heading-1" data-mpa-template="t" style="margin-top: 50px;margin-bottom: 30px;font-family: 'SF Mono', Monaco, 'Cascadia Code', 'Courier New', monospace;">
  <section style="display: flex;align-items: center;padding-left: 8px;border-left: 4px solid {self.colors['primary_color']};background: linear-gradient(90deg, {self.colors['bg_color_3']} 0%, transparent 100%);">
    <section mpa-none-content="t" style="display: flex;align-items: center;justify-content: center;width: 36px;height: 36px;background: {self.colors['primary_color']};color: white;font-weight: bold;font-size: 16px;border-radius: 6px;margin-right: 12px;flex-shrink: 0;">{index:02d}</section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 700;font-size: 20px;color: rgb(30, 30, 30);letter-spacing: 0.5px;padding: 12px 0;flex: 1;">
      <p style="line-height: 1.4em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="margin-left: 12px;margin-right: 12px;flex-shrink: 0;">{code_icon}</section>
  </section>
</section>'''

    def render_h2(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        chip_icon = self._get_chip_icon_svg()

        return f'''<section data-mpa-md-key="heading-2" data-mpa-template="t" style="display: flex;align-items: center;margin-top: 35px;margin-bottom: 20px;font-family: 'SF Mono', Monaco, monospace;">
  <section mpa-none-content="t" style="display: flex;align-items: center;justify-content: center;margin-right: 10px;flex-shrink: 0;">{chip_icon}</section>
  <section style="position: relative;">
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 600;font-size: 17px;color: rgb(40, 40, 40);line-height: 1.5;position: relative;padding-bottom: 6px;">
      <p style="line-height: 1.5em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="position: absolute;bottom: 0;left: 0;height: 2px;width: 60%;background: linear-gradient(90deg, {self.colors['secondary_color']} 0%, {self.colors['accent_color']} 100%);border-radius: 2px;"></section>
  </section>
</section>'''

    def render_quote(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="blockquote" data-mpa-template="t" style="margin: 25px 0;font-family: Optima-Regular, PingFangTC-light;">
  <section style="position: relative;background: {self.colors['bg_color_3']};border-radius: 8px;padding: 16px 20px 16px 48px;border-left: 3px solid {self.colors['accent_color']};box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);">
    <section mpa-none-content="t" style="position: absolute;left: 16px;top: 16px;width: 20px;height: 20px;">
      <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="10" cy="10" r="9" stroke="{self.colors['accent_color']}" stroke-width="1.5" fill="none"/>
        <path d="M10 6V11M10 14H10.01" stroke="{self.colors['accent_color']}" stroke-width="2" stroke-linecap="round"/>
      </svg>
    </section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 15px;color: rgb(55, 65, 81);line-height: 1.75em;letter-spacing: 0.3px;">
      <p style="line-height: 1.75em;margin: 0;">{text}</p>
    </section>
  </section>
</section>'''

    def render_intro(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        terminal_icon = self._get_terminal_icon_svg()

        return f'''<section data-mpa-md-key="intro" data-mpa-md-action-id="$id" style="margin: 30px 0 20px 0;position: relative;">
  <section mpa-none-content="t" style="display: flex;align-items: center;margin-bottom: 12px;">
    <section style="margin-right: 8px;">{terminal_icon}</section>
    <section style="height: 1px;flex: 1;background: linear-gradient(90deg, {self.colors['primary_color']} 0%, transparent 100%);"></section>
  </section>
  <section style="background: {self.colors['bg_color_3']};border-radius: 10px;padding: 20px 24px;border: 1px solid {self.colors['border_color']};position: relative;overflow: hidden;">
    <section mpa-none-content="t" style="position: absolute;top: -20px;right: -20px;width: 100px;height: 100px;background: {self.colors['primary_color']};opacity: 0.05;border-radius: 50%;"></section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: rgb(51, 51, 51);line-height: 1.8em;letter-spacing: 0.5px;font-family: Optima-Regular, PingFangTC-light;position: relative;z-index: 1;">
      <p style="line-height: 1.8em;margin: 0;">{text}</p>
    </section>
  </section>
</section>'''

    def render_highlight(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="margin: 20px 0;position: relative;">
  <section style="background: linear-gradient(135deg, {self.colors['bg_color_1']} 0%, {self.colors['bg_color_2']} 100%);border-radius: 8px;padding: 4px;position: relative;">
    <section style="background: white;border-radius: 6px;padding: 16px 20px;position: relative;">
      <section mpa-none-content="t" style="position: absolute;left: 8px;top: 50%;transform: translateY(-50%);width: 4px;height: 60%;background: {self.colors['accent_color']};border-radius: 2px;"></section>
      <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: rgb(51, 51, 51);line-height: 1.7em;padding-left: 16px;font-family: Optima-Regular, PingFangTC-light;">
        <p style="line-height: 1.7em;margin: 0;font-weight: 500;">{text}</p>
      </section>
    </section>
  </section>
</section>'''

    def render_list_item(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="font-size: 16px;margin-bottom: 12px;color: rgb(51, 51, 51);letter-spacing: 0.3px;font-family: Optima-Regular, PingFangTC-light;line-height: 1.6em;display: flex;align-items: flex-start;">
  <span style="min-width: 8px;width: 8px;height: 8px;background: {self.colors['primary_color']};margin-right: 12px;margin-top: 9px;clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);flex-shrink: 0;"></span>
  <p style="line-height: 1.6em;margin: 0;flex: 1;">{text}</p>
</section>'''
