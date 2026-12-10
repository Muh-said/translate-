# services.py
# -*- coding: utf-8 -*-

import asyncio
import logging
import re
from functools import lru_cache

from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests

log = logging.getLogger(__name__)
_TRANSLATION_LOCK = asyncio.Lock()
_MIN_REQUEST_INTERVAL = 1.0
_last_translation_request = 0.0

# ======================
# 1. DICTIONARYLAR
# (SEN YUBORGAN KODNI BU YERGA O'ZGARTIRMAY QO'YASAN)
# ======================

LATIN_TO_CYRILLIC = {
    'a': 'а', 'A': 'А',
    'b': 'б', 'B': 'Б',
    'd': 'д', 'D': 'Д',
    'e': 'е', 'E': 'Е',
    'f': 'ф', 'F': 'Ф',
    'g': 'г', 'G': 'Г',
    'h': 'ҳ', 'H': 'Ҳ',
    'i': 'и', 'I': 'И',
    'j': 'ж', 'J': 'Ж',
    'k': 'к', 'K': 'К',
    'l': 'л', 'L': 'Л',
    'm': 'м', 'M': 'М',
    'n': 'н', 'N': 'Н',
    'o': 'о', 'O': 'О',
    'p': 'п', 'P': 'П',
    'q': 'қ', 'Q': 'Қ',
    'r': 'р', 'R': 'Р',
    's': 'с', 'S': 'С',
    't': 'т', 'T': 'Т',
    'u': 'у', 'U': 'У',
    'v': 'в', 'V': 'В',
    'x': 'х', 'X': 'Х',
    'y': 'й', 'Y': 'Й',
    'z': 'з', 'Z': 'З',
    'ʼ': 'ъ',
}

# (QOLGAN ULKAN DICTIONARYLARINGNI SHU YERGA QO‘YASAN – O‘ZGARTIRMA)

# ======================
# 2. ASOSIY FUNKSIYA
# ======================

def latin_to_cyrillic(text: str) -> str:
    """
    Lotin → Kirill
    Oddiy, tez, xatosiz
    """
    if not text:
        return ""

    result = []

    for char in text:
        result.append(LATIN_TO_CYRILLIC.get(char, char))

    return "".join(result)


def cyrillic_to_latin(text: str) -> str:
    """
    Kirill → Lotin (oddiy revers)
    """
    if not text:
        return ""

    reverse_map = {v: k for k, v in LATIN_TO_CYRILLIC.items()}
    result = []

    for char in text:
        result.append(reverse_map.get(char, char))

    return "".join(result)


def _is_mostly_cyrillic(text: str) -> bool:
    """Matn asosan kiril harflaridan iboratmi tekshiradi."""
    cyrillic = sum(1 for c in text if '\u0400' <= c <= '\u04FF')
    return cyrillic > len(text) / 2


def kiril_lotin(text: str) -> str:
    """
    Avtomatik aniqlaydi: kiril bo'lsa lotinga, lotin bo'lsa kirilga o'giradi.
    """
    if not text:
        return ""
    if _is_mostly_cyrillic(text):
        return cyrillic_to_latin(text)
    return latin_to_cyrillic(text)


class TranslationUnavailable(Exception):
    """Raised when the translation provider cannot serve a request."""


@lru_cache(maxsize=512)
def _translate_cached(text: str, target: str) -> str:
    translator = GoogleTranslator(source="auto", target=target)
    return translator.translate(text)


async def translate_text(text: str, lang: str) -> str:
    """Translate with a global request limit, cache, and bounded rate-limit retries."""
    global _last_translation_request

    if not text or not text.strip():
        return ""

    target = lang if lang in {"en", "ru", "uz"} else "en"
    loop = asyncio.get_running_loop()

    async with _TRANSLATION_LOCK:
        for attempt in range(3):
            wait = _MIN_REQUEST_INTERVAL - (loop.time() - _last_translation_request)
            if wait > 0:
                await asyncio.sleep(wait)

            _last_translation_request = loop.time()
            try:
                result = await asyncio.to_thread(_translate_cached, text.strip(), target)
                if not result:
                    raise TranslationUnavailable("Empty response from translation provider")
                return result
            except TooManyRequests as exc:
                if attempt == 2:
                    log.warning("Google Translate rate limit persisted after retries")
                    raise TranslationUnavailable from exc
                await asyncio.sleep(2 ** (attempt + 1))
            except TranslationUnavailable:
                raise
            except Exception as exc:
                log.warning("Translation provider request failed: %s", type(exc).__name__)
                raise TranslationUnavailable from exc

    raise TranslationUnavailable
