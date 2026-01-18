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

# structure_parser.py
import json
import os
from datetime import datetime
from llm_base import get_default_client

# 初始化LLM客户端
llm_client = get_default_client()

SYSTEM_PROMPT = """你是文章结构语义分析器。

任务：把输入文章按语义切成 block，输出 JSON 数组，类型仅限
h1 | h2 | h3 | paragraph | quote | list | code | highlight | intro 

【重要规则】标题层级：
1. h1 = 文章标题（全文最多且仅有一个，如果文章没有明确的总标题，则不使用h1）
2. h2 = 一级章节标题（文章的主要章节）
3. h3 = 二级章节标题（章节内的子标题）
4. 如果文章没有总标题，则从h2开始，不要使用h1

思考流程（仅思考，不输出）：
1. 先通读全文，判断是否有文章标题：
   - 如果第一行是明确的总标题（概括全文主题） → h1
   - 如果文章直接从章节开始，没有总标题 → 不使用h1，从h2开始
2. 判断每个段落在全文中的"功能"：
   - 文章开头引言/导语（第一个标题之前的所有paragraph） → intro
   - 引用/佐证 → quote
   - 并列、对比、排比、年份/数据罗列 → list
   - 总结性强调 → highlight
   - 代码块或 ``` 包裹 → code
   - 其余 → paragraph
3. 特别注意：
   - 第一个标题（h1或h2）之前的所有paragraph类型，应该标记为intro类型（文章引言）
   - 全文只能有0个或1个h1
   - 如果没有h1，第一级标题使用h2
4. 每一段作为一个 block
5. 保留原始文本
6. 只输出 JSON，不要解释
"""

def save_blocks(blocks: list, save_cache: bool = False) -> str:
    """
    保存 blocks 到 JSON 文件

    Args:
        blocks: 文章结构数据
        save_cache: 是否保存为最新缓存文件

    Returns:
        保存的文件路径
    """
    # 创建output文件夹
    os.makedirs("output", exist_ok=True)

    # 生成带时间戳的文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    timestamped_path = os.path.join("output", f"blocks_{timestamp}.json")

    # 保存带时间戳的版本
    with open(timestamped_path, "w", encoding="utf-8") as f:
        json.dump(blocks, f, ensure_ascii=False, indent=2)

    # 同时保存为缓存文件（最新版本）
    if save_cache:
        cache_path = os.path.join("output", "blocks_cache.json")
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(blocks, f, ensure_ascii=False, indent=2)

    return timestamped_path


def load_blocks_from_cache() -> list:
    """
    从缓存文件加载 blocks

    Returns:
        文章结构数据，如果文件不存在返回 None
    """
    cache_path = os.path.join("output", "blocks_cache.json")

    if not os.path.exists(cache_path):
        return None

    try:
        with open(cache_path, "r", encoding="utf-8") as f:
            blocks = json.load(f)
        return blocks
    except Exception as e:
        print(f"⚠️ 加载缓存失败: {e}")
        return None


def analyze_article(text: str, use_cache: bool = False, save_result: bool = True) -> list:
    """
    分析文章结构

    Args:
        text: 文章内容
        use_cache: 是否优先使用缓存
        save_result: 是否保存分析结果

    Returns:
        文章结构数据（blocks列表）
    """
    # 如果启用缓存且缓存存在，直接返回
    if use_cache:
        cached_blocks = load_blocks_from_cache()
        if cached_blocks:
            print("✅ 使用缓存的文章结构（跳过AI分析）")
            print(f"📁 缓存文件: output/blocks_cache.json")
            return cached_blocks
        else:
            print("⚠️ 未找到缓存文件，将调用AI分析")

    # 调用 AI 分析
    provider = llm_client.get_provider()
    print(f"🤖 正在调用 {provider.upper()} AI 分析文章结构...")

    # 使用统一的chat_completion接口
    content = llm_client.chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ]
    )

    blocks = json.loads(content)

    # 保存结果
    if save_result:
        saved_path = save_blocks(blocks, save_cache=True)
        print(f"💾 已保存文章结构: {saved_path}")
        print(f"💾 已更新缓存: output/blocks_cache.json")

    return blocks
