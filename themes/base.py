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

# themes/base.py - 主题基类

from abc import ABC, abstractmethod
from typing import Dict, Optional


class Theme(ABC):
    """主题基类，定义所有主题必须实现的接口"""

    def __init__(self, color_variant: str = "default"):
        """
        初始化主题

        Args:
            color_variant: 颜色变体，用于支持同一样式的不同配色
        """
        requested_variant = color_variant or "default"
        # _get_colors 可能会返回 (colors_dict, actual_variant) 元组
        result = self._get_colors(requested_variant)

        # 兼容两种返回格式
        if isinstance(result, tuple):
            self.colors, self.color_variant = result
        else:
            self.colors = result
            self.color_variant = requested_variant

        self._validate_colors()

    @abstractmethod
    def _get_colors(self, variant: str) -> Dict[str, str]:
        """
        获取颜色配置

        Args:
            variant: 颜色变体名称

        Returns:
            颜色配置字典
        """
        pass

    def _validate_colors(self) -> None:
        """
        验证颜色配置是否完整

        Raises:
            ValueError: 如果颜色配置缺失必要字段
        """
        if not isinstance(self.colors, dict):
            raise ValueError(f"主题 {self.__class__.__name__} 的颜色配置必须是字典类型")

        if not self.colors:
            raise ValueError(f"主题 {self.__class__.__name__} 的颜色配置不能为空")

    def _safe_text(self, text: Optional[str]) -> str:
        """
        安全处理文本输入

        Args:
            text: 输入文本（可能为None）

        Returns:
            安全的文本字符串
        """
        if text is None:
            return ""
        return str(text).strip()

    @abstractmethod
    def render_h1(self, text: str, index: int) -> str:
        """
        渲染一级标题（h2对应的样式）

        Args:
            text: 标题文本
            index: 标题序号

        Returns:
            HTML字符串
        """
        pass

    @abstractmethod
    def render_h2(self, text: str) -> str:
        """
        渲染二级标题（h3对应的样式）

        Args:
            text: 标题文本

        Returns:
            HTML字符串
        """
        pass

    @abstractmethod
    def render_quote(self, text: str) -> str:
        """
        渲染引用块

        Args:
            text: 引用文本

        Returns:
            HTML字符串
        """
        pass

    @abstractmethod
    def render_intro(self, text: str) -> str:
        """
        渲染文章引言

        Args:
            text: 引言文本

        Returns:
            HTML字符串
        """
        pass

    @abstractmethod
    def render_highlight(self, text: str) -> str:
        """
        渲染高亮段落

        Args:
            text: 高亮文本

        Returns:
            HTML字符串
        """
        pass

    @abstractmethod
    def render_list_item(self, text: str, index: int) -> str:
        """
        渲染列表项

        Args:
            text: 列表项文本
            index: 列表项序号（从1开始）

        Returns:
            HTML字符串
        """
        pass

    def get_theme_name(self) -> str:
        """获取主题名称"""
        return self.__class__.__name__

    def get_color_variant(self) -> str:
        """获取当前颜色变体"""
        return self.color_variant

    def get_available_variants(self) -> list:
        """
        获取该主题可用的颜色变体列表

        Returns:
            颜色变体名称列表
        """
        if hasattr(self.__class__, 'COLORS'):
            return list(self.__class__.COLORS.keys())
        return []

    def validate_variant(self, variant: str) -> bool:
        """
        验证颜色变体是否有效

        Args:
            variant: 颜色变体名称

        Returns:
            是否有效
        """
        return variant in self.get_available_variants()

    def __repr__(self) -> str:
        """字符串表示"""
        return f"{self.get_theme_name()}(variant='{self.color_variant}')"
