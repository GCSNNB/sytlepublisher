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

# themes/paper.py - Paper主题（纸质笔记风格）

from typing import Dict
from .base import Theme


class PaperTheme(Theme):
    """纸质笔记主题 - 手写笔记的温暖风格，标题可左可中"""

    COLORS = {
        "notebook": {
            "name": "笔记本",
            "primary_color": "rgb(59, 130, 246)",
            "secondary_color": "rgb(147, 51, 234)",
            "accent_color": "rgb(236, 72, 153)",
            "bg_color_1": "rgb(254, 252, 232)",
            "bg_color_2": "rgb(255, 251, 235)",
            "bg_color_3": "rgb(255, 255, 250)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(229, 231, 235)",
            "line_color": "rgb(219, 234, 254)",
        },
        "kraft": {
            "name": "牛皮纸",
            "primary_color": "rgb(146, 64, 14)",
            "secondary_color": "rgb(217, 119, 6)",
            "accent_color": "rgb(234, 179, 8)",
            "bg_color_1": "rgb(254, 243, 199)",
            "bg_color_2": "rgb(254, 249, 195)",
            "bg_color_3": "rgb(255, 251, 235)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(253, 230, 138)",
            "line_color": "rgb(254, 240, 138)",
        },
        "mint": {
            "name": "薄荷笔记",
            "primary_color": "rgb(5, 150, 105)",
            "secondary_color": "rgb(16, 185, 129)",
            "accent_color": "rgb(52, 211, 153)",
            "bg_color_1": "rgb(236, 253, 245)",
            "bg_color_2": "rgb(240, 253, 244)",
            "bg_color_3": "rgb(247, 254, 251)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(167, 243, 208)",
            "line_color": "rgb(209, 250, 229)",
        },
        "lavender": {
            "name": "薰衣草",
            "primary_color": "rgb(109, 40, 217)",
            "secondary_color": "rgb(139, 92, 246)",
            "accent_color": "rgb(167, 139, 250)",
            "bg_color_1": "rgb(245, 243, 255)",
            "bg_color_2": "rgb(237, 233, 254)",
            "bg_color_3": "rgb(250, 245, 255)",
            "text_color": "rgb(51, 51, 51)",
            "border_color": "rgb(221, 214, 254)",
            "line_color": "rgb(233, 213, 255)",
        },
    }

    def _get_colors(self, variant: str):
        actual_variant = variant
        if not variant or variant not in self.COLORS:
            if variant:
                print(f"⚠️  颜色变体 '{variant}' 不存在，使用默认变体 'notebook'")
            actual_variant = "notebook"
        return self.COLORS[actual_variant].copy(), actual_variant

    def _get_pencil_svg(self) -> str:
        """获取铅笔图标SVG"""
        return f'''<svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M13.5858 3.58579C14.3668 2.80474 15.6332 2.80474 16.4142 3.58579C17.1953 4.36683 17.1953 5.63316 16.4142 6.41421L6.41421 16.4142L2 18L3.58579 13.5858L13.5858 3.58579Z" stroke="{self.colors['primary_color']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>'''

    def _get_bookmark_svg(self) -> str:
        """获取书签图标SVG"""
        return f'''<svg width="18" height="22" viewBox="0 0 18 22" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M1 21V3C1 1.89543 1.89543 1 3 1H15C16.1046 1 17 1.89543 17 3V21L9 17L1 21Z" stroke="{self.colors['accent_color']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>'''

    def _get_clip_svg(self) -> str:
        """获取回形针图标SVG"""
        return f'''<svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M10.5 3.5L5.5 8.5C4.67157 9.32843 4.67157 10.6716 5.5 11.5C6.32843 12.3284 7.67157 12.3284 8.5 11.5L13.5 6.5C15.1569 4.84315 15.1569 2.15685 13.5 0.5C11.8431 -1.15685 9.15685 -1.15685 7.5 0.5L2.5 5.5C0.0147185 7.98528 0.0147185 11.9853 2.5 14.4706C4.98528 16.9559 8.98528 16.9559 11.4706 14.4706L16.5 9.5" stroke="{self.colors['secondary_color']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>'''

    def _get_checkmark_svg(self) -> str:
        """获取对勾图标SVG"""
        return f'''<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M13.5 4.5L6 12L2.5 8.5" stroke="{self.colors['accent_color']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>'''

    def render_h1(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        pencil = self._get_pencil_svg()

        return f'''<section data-mpa-md-key="heading-1" data-mpa-template="t" style="margin-top: 50px;margin-bottom: 32px;font-family: 'Segoe UI', 'PingFang SC', sans-serif;">
  <section style="position: relative;padding: 16px 0;background: repeating-linear-gradient(180deg, transparent, transparent 31px, {self.colors['line_color']} 31px, {self.colors['line_color']} 32px);">
    <section style="display: flex;align-items: center;padding: 0 12px;background: {self.colors['bg_color_3']};position: relative;">
      <section mpa-none-content="t" style="display: flex;align-items: center;justify-content: center;width: 32px;height: 32px;background: {self.colors['primary_color']};color: white;font-weight: bold;font-size: 14px;border-radius: 50%;margin-right: 14px;flex-shrink: 0;box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);">{index:02d}</section>
      <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 700;font-size: 21px;color: {self.colors['text_color']};line-height: 1.4;letter-spacing: 0.5px;flex: 1;background: {self.colors['bg_color_3']};padding-right: 8px;">
        <p style="line-height: 1.4em;margin: 0;">{text}</p>
      </section>
      <section mpa-none-content="t" style="margin-left: 8px;flex-shrink: 0;">{pencil}</section>
    </section>
    <section mpa-none-content="t" style="position: absolute;bottom: 0;left: 12px;width: 60px;height: 3px;background: {self.colors['secondary_color']};border-radius: 2px;"></section>
  </section>
</section>'''

    def render_h2(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        bookmark = self._get_bookmark_svg()

        return f'''<section data-mpa-md-key="heading-2" data-mpa-template="t" style="display: flex;align-items: center;margin-top: 36px;margin-bottom: 22px;font-family: 'Segoe UI', 'PingFang SC', sans-serif;position: relative;">
  <section mpa-none-content="t" style="position: absolute;left: 0;top: -6px;">{bookmark}</section>
  <section style="flex: 1;padding-left: 32px;">
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-weight: 600;font-size: 17px;color: {self.colors['primary_color']};line-height: 1.5;letter-spacing: 0.3px;position: relative;">
      <p style="line-height: 1.5em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="width: 100%;height: 1px;background: repeating-linear-gradient(90deg, {self.colors['border_color']} 0px, {self.colors['border_color']} 4px, transparent 4px, transparent 8px);margin-top: 6px;"></section>
  </section>
</section>'''

    def render_quote(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        clip = self._get_clip_svg()

        return f'''<section data-mpa-md-key="blockquote" data-mpa-template="t" style="margin: 26px 0;font-family: 'Segoe UI', 'PingFang SC', sans-serif;">
  <section style="position: relative;background: {self.colors['bg_color_2']};border-radius: 4px;padding: 18px 22px 18px 56px;border: 1px dashed {self.colors['border_color']};box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);">
    <section mpa-none-content="t" style="position: absolute;left: 20px;top: 18px;">{clip}</section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 15px;color: {self.colors['text_color']};line-height: 1.8em;letter-spacing: 0.3px;font-style: italic;">
      <p style="line-height: 1.8em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="position: absolute;top: 8px;right: 8px;font-size: 40px;color: {self.colors['border_color']};line-height: 1;font-family: serif;opacity: 0.3;">"</section>
  </section>
</section>'''

    def render_intro(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="intro" data-mpa-md-action-id="$id" style="margin: 32px 0 24px 0;font-family: 'Segoe UI', 'PingFang SC', sans-serif;">
  <section style="position: relative;background: {self.colors['bg_color_1']};border-radius: 8px;padding: 22px 26px;border-left: 4px solid {self.colors['accent_color']};box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);">
    <section mpa-none-content="t" style="position: absolute;top: 0;right: 0;width: 0;height: 0;border-style: solid;border-width: 0 32px 32px 0;border-color: transparent {self.colors['bg_color_2']} transparent transparent;opacity: 0.5;"></section>
    <section mpa-none-content="t" style="font-size: 11px;color: {self.colors['accent_color']};font-weight: 600;letter-spacing: 1.5px;margin-bottom: 10px;text-transform: uppercase;">Introduction</section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: {self.colors['text_color']};line-height: 1.85em;letter-spacing: 0.3px;">
      <p style="line-height: 1.85em;margin: 0;">{text}</p>
    </section>
    <section mpa-none-content="t" style="position: absolute;bottom: 12px;right: 16px;width: 8px;height: 8px;background: {self.colors['accent_color']};border-radius: 50%;opacity: 0.4;"></section>
    <section mpa-none-content="t" style="position: absolute;bottom: 12px;right: 30px;width: 6px;height: 6px;background: {self.colors['accent_color']};border-radius: 50%;opacity: 0.3;"></section>
  </section>
</section>'''

    def render_highlight(self, text: str) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="margin: 20px 0;font-family: 'Segoe UI', 'PingFang SC', sans-serif;">
  <section style="position: relative;background: linear-gradient(to right, {self.colors['bg_color_1']} 0%, {self.colors['bg_color_3']} 100%);border-radius: 6px;padding: 16px 20px;border-top: 2px solid {self.colors['secondary_color']};border-bottom: 2px solid {self.colors['secondary_color']};box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);">
    <section mpa-none-content="t" style="position: absolute;left: 8px;top: 50%;transform: translateY(-50%);width: 4px;height: 70%;background: {self.colors['secondary_color']};border-radius: 2px;opacity: 0.6;"></section>
    <section data-mpa-md-content="t" data-mpa-md-action-id="$id" style="font-size: 16px;color: {self.colors['text_color']};line-height: 1.7em;letter-spacing: 0.3px;padding-left: 16px;font-weight: 500;">
      <p style="line-height: 1.7em;margin: 0;">{text}</p>
    </section>
  </section>
</section>'''

    def render_list_item(self, text: str, index: int) -> str:
        text = self._safe_text(text)
        if not text:
            return ""

        checkmark = self._get_checkmark_svg()

        return f'''<section data-mpa-md-key="text" data-mpa-md-action-id="$id" style="font-size: 16px;margin-bottom: 12px;color: {self.colors['text_color']};letter-spacing: 0.3px;font-family: 'Segoe UI', 'PingFang SC', sans-serif;line-height: 1.7em;display: flex;align-items: flex-start;">
  <span style="min-width: 24px;height: 24px;display: flex;align-items: center;justify-content: center;background: {self.colors['bg_color_1']};border: 1.5px solid {self.colors['accent_color']};border-radius: 4px;margin-right: 12px;margin-top: 2px;flex-shrink: 0;">{checkmark}</span>
  <p style="line-height: 1.7em;margin: 0;flex: 1;">{text}</p>
</section>'''
