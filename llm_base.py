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

# llm_base.py
"""
LLM基础模块：统一封装大模型调用的可复用部分
支持OpenAI和通义千问两种LLM提供商
"""

import os
from typing import List, Dict, Optional
from openai import OpenAI
import dashscope
from dotenv import load_dotenv


class LLMClient:
    """统一的LLM客户端类，支持多种提供商"""

    def __init__(
        self,
        provider: Optional[str] = None,
        model: Optional[str] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 60.0
    ):
        """
        初始化LLM客户端

        Args:
            provider: LLM提供商 ("qwen" 或 "openai")，默认从环境变量读取
            model: 模型名称，默认从环境变量读取
            api_key: API密钥，默认从环境变量读取
            base_url: API基础URL，仅OpenAI需要，默认从环境变量读取
            timeout: 请求超时时间（秒）
        """
        # 加载环境变量
        load_dotenv()

        # 配置提供商
        self.provider = provider or os.getenv("LLM_PROVIDER", "qwen")

        if self.provider not in ["qwen", "openai"]:
            raise ValueError(f"不支持的LLM提供商: {self.provider}")

        # 初始化客户端
        self._init_client(model, api_key, base_url, timeout)

    def _init_client(
        self,
        model: Optional[str],
        api_key: Optional[str],
        base_url: Optional[str],
        timeout: float
    ):
        """初始化具体的LLM客户端"""
        if self.provider == "qwen":
            self._init_qwen_client(model, api_key)
        elif self.provider == "openai":
            self._init_openai_client(model, api_key, base_url, timeout)

    def _init_qwen_client(self, model: Optional[str], api_key: Optional[str]):
        """初始化通义千问客户端"""
        # 获取API Key
        self.api_key = api_key or os.getenv("QWEN_API_KEY")
        if not self.api_key:
            raise ValueError("请设置 QWEN_API_KEY 环境变量或传入 api_key 参数")

        # 设置dashscope的API Key（用于原生SDK）
        dashscope.api_key = self.api_key

        # 同时创建OpenAI兼容的客户端（用于统一接口）
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
        )

        # 设置模型
        self.model = model or os.getenv("QWEN_MODEL", "qwen-max")

    def _init_openai_client(
        self,
        model: Optional[str],
        api_key: Optional[str],
        base_url: Optional[str],
        timeout: float
    ):
        """初始化OpenAI客户端"""
        # 获取API Key
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("请设置 OPENAI_API_KEY 环境变量或传入 api_key 参数")

        # 获取Base URL（可选，用于代理或兼容服务）
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL")

        # 创建客户端
        if self.base_url:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                timeout=timeout
            )
        else:
            self.client = OpenAI(api_key=self.api_key, timeout=timeout)

        # 设置模型
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4")

    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 1.0,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        """
        统一的聊天补全接口

        Args:
            messages: 消息列表 [{"role": "system/user/assistant", "content": "..."}]
            model: 模型名称，默认使用初始化时的模型
            temperature: 温度参数
            max_tokens: 最大生成token数
            **kwargs: 其他模型参数

        Returns:
            模型返回的文本内容
        """
        use_model = model or self.model

        try:
            if self.provider == "qwen":
                # 使用原生dashscope SDK（更稳定）
                response = dashscope.Generation.call(
                    model=use_model,
                    messages=messages,
                    result_format="message",
                    temperature=temperature,
                    max_tokens=max_tokens,
                    **kwargs
                )

                # 检查响应状态
                if response.status_code != 200:
                    raise Exception(f"API调用失败: {response.message}")

                content = response["output"]["choices"][0]["message"]["content"]

            elif self.provider == "openai":
                # 使用OpenAI SDK
                completion_kwargs = {
                    "model": use_model,
                    "messages": messages,
                    "temperature": temperature
                }

                if max_tokens:
                    completion_kwargs["max_tokens"] = max_tokens

                completion_kwargs.update(kwargs)

                response = self.client.chat.completions.create(**completion_kwargs)
                content = response.choices[0].message.content

            return content

        except Exception as e:
            error_msg = f"❌ {self.provider.upper()} API 调用失败: {e}"
            if self.provider == "openai" and hasattr(self, 'base_url'):
                error_msg += f"\n🔧 Base URL: {self.base_url}"
            error_msg += f"\n🔧 Model: {use_model}"
            error_msg += "\n💡 请检查网络连接、API Key 和配置"
            raise Exception(error_msg)

    def get_provider(self) -> str:
        """获取当前LLM提供商"""
        return self.provider

    def get_model(self) -> str:
        """获取当前使用的模型"""
        return self.model


# 全局默认客户端实例（用于向后兼容）
_default_client: Optional[LLMClient] = None


def get_default_client() -> LLMClient:
    """获取或创建默认的LLM客户端"""
    global _default_client
    if _default_client is None:
        _default_client = LLMClient()
    return _default_client


def create_client(
    provider: Optional[str] = None,
    model: Optional[str] = None,
    **kwargs
) -> LLMClient:
    """
    创建新的LLM客户端实例

    Args:
        provider: LLM提供商
        model: 模型名称
        **kwargs: 其他初始化参数

    Returns:
        LLMClient实例
    """
    return LLMClient(provider=provider, model=model, **kwargs)
