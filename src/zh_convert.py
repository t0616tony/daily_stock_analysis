# -*- coding: utf-8 -*-
"""繁簡轉換：依環境變數 CHINESE_CONVERT（例如 s2twp＝簡體轉台灣繁體含用語）統一轉換輸出文字。

報告檔、推播、日誌共用同一個轉換器；未設定或套件缺失時原樣回傳，不影響主流程。
"""
import logging
import os
from functools import lru_cache
from typing import Optional


@lru_cache(maxsize=1)
def _get_converter():
    mode = (os.getenv("CHINESE_CONVERT") or "").strip()
    if not mode:
        return None
    try:
        from opencc import OpenCC
        return OpenCC(mode)
    except Exception as exc:  # pragma: no cover
        logging.getLogger(__name__).warning("OpenCC init failed (%s): %s", mode, exc)
        return None


def convert_chinese(text: Optional[str]) -> Optional[str]:
    converter = _get_converter()
    if converter is None or not text or not isinstance(text, str):
        return text
    try:
        return converter.convert(text)
    except Exception:  # pragma: no cover
        return text
