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

# themes/elegant.py - Elegant主题（优雅杂志风格）

from typing import Dict
from .base import Theme


class ElegantTheme(Theme):
    """优雅杂志主题 - 高端大气的出版物风格，标题居中"""

    COLORS = {
        "classic": {
            "name": "经典黑金",
            "primary_color": "rgb(31, 31, 31)",
            "secondary_color": "rgb(212, 175, 55)",
            "accent_color": "rgb(184, 134, 11)",
            "bg_color_1": "rgb(250, 250, 248)",
            "bg_color_2": "rgb(245, 245, 243)",
            "bg_color_3": "rgb(255, 254, 251)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(230, 230, 225)",
        },
        "sapphire": {
            "name": "蓝宝石",
            "primary_color": "rgb(30, 58, 138)",
            "secondary_color": "rgb(59, 130, 246)",
            "accent_color": "rgb(147, 197, 253)",
            "bg_color_1": "rgb(239, 246, 255)",
            "bg_color_2": "rgb(224, 242, 254)",
            "bg_color_3": "rgb(248, 250, 252)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(191, 219, 254)",
        },
        "emerald": {
            "name": "祖母绿",
            "primary_color": "rgb(6, 78, 59)",
            "secondary_color": "rgb(16, 185, 129)",
            "accent_color": "rgb(52, 211, 153)",
            "bg_color_1": "rgb(236, 253, 245)",
            "bg_color_2": "rgb(209, 250, 229)",
            "bg_color_3": "rgb(247, 254, 251)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(167, 243, 208)",
        },
        "ruby": {
            "name": "红宝石",
            "primary_color": "rgb(127, 29, 29)",
            "secondary_color": "rgb(220, 38, 38)",
            "accent_color": "rgb(248, 113, 113)",
            "bg_color_1": "rgb(254, 242, 242)",
            "bg_color_2": "rgb(254, 226, 226)",
            "bg_color_3": "rgb(255, 251, 251)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(254, 202, 202)",
        },
    }

    def _get_colors(self, variant: str):
        actual_variant = variant
        if not variant or variant not in self.COLORS:
            if variant:
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'classic'")
            actual_variant = "classic"
        return self.COLORS[actual_variant].copy(), actual_variant

    def _get_ornament_svg(self) -> str:
        """获取装饰花纹SVG"""
        return f'''<svg width="40" height="8" viewBox="0 0 40 8" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="4" cy="4" r="2" fill="{self.colors['secondary_color']}"/>
            <circle cx="20" cy="4" r="3" fill="{self.colors['secondary_color']}"/>
            <circle cx="36" cy="4" r="2" fill="{self.colors['secondary_color']}"/>
            <line x1="7" y1="4" x2="17" y2="4" stroke="{self.colors['secondary_color']}" stroke-width="1"/>
            <line x1="23" y1="4" x2="33" y2="4" stroke="{self.colors['secondary_color']}" stroke-width="1"/>
        </svg>'''

    def _get_quote_svg(self) -> str:
        """获取引号SVG"""
        return f'''<svg width="32" height="28" viewBox="0 0 32 28" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M0 28V16.5C0 11.6667 1.16667 7.77778 3.5 4.83333C5.83333 1.88889 8.94444 0.222222 12.8333 0V4.66667C10.5 4.66667 8.53333 5.5 6.93333 7.16667C5.33333 8.83333 4.53333 10.8333 4.53333 13.1667H14V28H0ZM18 28V16.5C18 11.6667 19.1667 7.77778 21.5 4.83333C23.8333 1.88889 26.9444 0.222222 30.8333 0V4.66667C28.5 4.66667 26.5333 5.5 24.9333 7.16667C23.3333 8.83333 22.5333 10.8333 22.5333 13.1667H32V28H18Z" fill="{self.colors['border_color']}" opacity="0.3"/>
        </svg>'''

    def _get_star_svg(self) -> str:
        """获取星星装饰SVG"""
        return f'''<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M8 0L9.79611 5.87336L16 6.10081L11.4377 10.1266L13.0902 16L8 12.4734L2.90983 16L4.56228 10.1266L0 6.10081L6.20389 5.87336L8 0Z" fill="{self.colors['accent_color']}"/>
        </svg>'''

    def render_h1(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        ornament = self._get_ornament_svg()

        return f'''<section data-mpa-md-key="heading-1" data-mpa-template="t" style="margin-top: 55px;margin-bottom: 35px;font-family: 'Georgia', 'Palatino', serif;text-align: center;">
  <section style="display: flex;flex-direction: column;align-items: center;">
    <section mpa-none-content="t" style="display: flex;align-items: center;justify-content: center;margin-bottom: 12px;">{ornament}</section>
    <section style="display: flex;align-items: center;justify-content: center;margin-bottom: 8px;">
      <section mpa-none-content="t" style="width: 50px;height: 1px;background: {self.colors['border_color']};margin-right: 15px;"></section>
      <section mpa-none-content="t" style="font-family: 'Georgia', serif;font-size: 18px;color: {self.colors['secondary_color']};font-weight: 600;letter-spacing: 3px;">CHAPTER {index:02d}</section>
      <section mpa-none-content="t" style="width: 50px;height: 1px;background: {self.colors['border_color']};margin-left: 15px;"></section>
    </section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 700;font-size: 22px;color: {self.colors['primary_color']};line-height: 1.4;letter-spacing: 1.5px;padding: 0 20px;max-width: 80%;">
      <p style="line-height: 1.4em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="width: 80px;height: 2px;background: linear-gradient(90deg, transparent 0%, {self.colors['secondary_color']} 50%, transparent 100%);margin-top: 12px;"></section>
  </section>
</section>'''

    def render_h2(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        star = self._get_star_svg()

        return f'''<section data-mpa-md-key="heading-2" data-mpa-template="t" style="margin-top: 40px;margin-bottom: 22px;font-family: 'Georgia', serif;text-align: center;">
  <section style="display: flex;flex-direction: column;align-items: center;">
    <section mpa-none-content="t" style="margin-bottom: 8px;">{star}</section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 600;font-size: 18px;color: {self.colors['primary_color']};line-height: 1.5;letter-spacing: 1px;">
      <p style="line-height: 1.5em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="width: 40px;height: 1px;background: {self.colors['secondary_color']};margin-top: 8px;"></section>
  </section>
</section>'''

    def render_quote(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        quote_svg = self._get_quote_svg()

        return f'''<section data-mpa-md-key="blockquote" data-mpa-template="t" style="margin: 30px 0;font-family: 'Georgia', serif;">
  <section style="position: relative;background: {self.colors['bg_color_2']};border-radius: 0;padding: 28px 32px;border-top: 2px solid {self.colors['secondary_color']};border-bottom: 2px solid {self.colors['secondary_color']};box-shadow: inset 0 0 0 1px {self.colors['border_color']};">
    <section mpa-none-content="t" style="position: absolute;left: 20px;top: 20px;opacity: 0.6;">{quote_svg}</section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: {self.colors['text_color']};line-height: 1.85em;font-style: italic;letter-spacing: 0.5px;padding-left: 28px;">
      <p style="line-height: 1.85em;margin: 0;">{text}</p>
    </section>
  </section>
</section>'''

    def render_intro(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="intro" data-mpa-md-action-id="$id" style="margin: 35px 0 25px 0;font-family: 'Georgia', serif;">
  <section style="position: relative;background: {self.colors['bg_color_1']};border-radius: 0;padding: 24px 28px;border-left: 3px solid {self.colors['secondary_color']};border-right: 3px solid {self.colors['secondary_color']};box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);">
    <section mpa-none-content="t" style="position: absolute;top: -8px;left: 50%;transform: translateX(-50%);background: white;padding: 0 12px;">
      <section style="font-size: 11px;color: {self.colors['secondary_color']};font-weight: 600;letter-spacing: 2px;font-family: sans-serif;">INTRODUCTION</section>
    </section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: {self.colors['text_color']};line-height: 1.9em;letter-spacing: 0.5px;text-align: justify;">
      <p style="line-height: 1.9em;margin: 0;text-indent: 2em;">{text}</p>
    </section>
  </section>
</section>'''

    def render_highlight(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="margin: 22px 0;font-family: 'Georgia', serif;">
  <section style="position: relative;background: {self.colors['bg_color_3']};border: 1px dashed {self.colors['secondary_color']};border-radius: 0;padding: 18px 24px;">
    <section mpa-none-content="t" style="position: absolute;top: -1px;left: -1px;width: 20px;height: 20px;border-top: 2px solid {self.colors['secondary_color']};border-left: 2px solid {self.colors['secondary_color']};"></section>
    <section mpa-none-content="t" style="position: absolute;bottom: -1px;right: -1px;width: 20px;height: 20px;border-bottom: 2px solid {self.colors['secondary_color']};border-right: 2px solid {self.colors['secondary_color']};"></section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: {self.colors['text_color']};line-height: 1.75em;letter-spacing: 0.3px;font-weight: 500;">
      <p style="line-height: 1.75em;margin: 0;">{text}</p>
    </section>
  </section>
</section>'''

    def render_list_item(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="font-size: 16px;margin-bottom: 14px;color: {self.colors['text_color']};letter-spacing: 0.3px;font-family: 'Georgia', serif;line-height: 1.7em;display: flex;align-items: flex-start;">
  <span style="min-width: 24px;height: 24px;display: flex;align-items: center;justify-content: center;border: 1.5px solid {self.colors['secondary_color']};color: {self.colors['secondary_color']};font-size: 12px;font-weight: 600;margin-right: 12px;margin-top: 2px;flex-shrink: 0;font-family: sans-serif;">{index}</span>
  <p style="line-height: 1.7em;margin: 0;flex: 1;">{text}</p>
</section>'''
