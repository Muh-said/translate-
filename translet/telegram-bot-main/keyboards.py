# -*- coding: utf-8 -*-
# Til tanlash tugmalari pastki keyboard'da doim ko'rinib turadi.

from telegram import KeyboardButton, ReplyKeyboardMarkup

TIL_TUGMALARI = {
    "🇬🇧 inglizcha": "en",
    "🇷🇺 ruscha": "ru",
    "🇺🇿 o'zbekcha": "uz",
    "🔤 kiril ↔ lotin": "translit",
    "eng": "en",
    "en": "en",
    "1": "en",
    "rus": "ru",
    "ru": "ru",
    "2": "ru",
    "uz": "uz",
    "uzbek": "uz",
    "3": "uz",
    "lotin": "translit",
    "kiril": "translit",
    "translit": "translit",
    "4": "translit",
}


def til_tanlash_matni():
    """Til tanlash uchun tugmalarni qisqa tushuntiradi."""
    return "Salom! Tarjimon bot.\n\nTilni quyidagi tugmalardan tanlang:"


def til_tanlash_keyboard() -> ReplyKeyboardMarkup:
    """Persistent til tanlash keyboard'i."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton("🇬🇧 Inglizcha"),
                KeyboardButton("🇷🇺 Ruscha"),
            ],
            [
                KeyboardButton("🇺🇿 O'zbekcha"),
                KeyboardButton("🔤 Kiril ↔ Lotin"),
            ],
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
        is_persistent=True,
    )
