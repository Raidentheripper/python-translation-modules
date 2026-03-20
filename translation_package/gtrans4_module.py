"""
Модуль 1: асинхронні функції перекладу на базі googletrans 4.0.0rc1
Сумісний з Python 3.13 і вище.
"""

import asyncio
from googletrans import Translator, LANGUAGES

# Словники для конвертації між кодами та назвами мов
CODE_TO_NAME = {code: name for code, name in LANGUAGES.items()}
NAME_TO_CODE = {name.lower(): code for code, name in LANGUAGES.items()}


def _resolve_code(lang: str) -> str | None:
    """Конвертує назву або код мови в ISO-код. Повертає None якщо не знайдено."""
    lang_lower = lang.lower()
    if lang_lower in CODE_TO_NAME:
        return lang_lower
    if lang_lower in NAME_TO_CODE:
        return NAME_TO_CODE[lang_lower]
    return None


async def TransLate(text: str, src: str, dest: str) -> str:
    """
    Асинхронно перекладає текст з мови src на мову dest.
    src може бути 'auto' для автоматичного визначення мови.
    """
    dest_code = _resolve_code(dest)
    if dest_code is None:
        return f"Помилка: мову '{dest}' не знайдено."

    if src.lower() != "auto":
        src_code = _resolve_code(src)
        if src_code is None:
            return f"Помилка: мову '{src}' не знайдено."
    else:
        src_code = "auto"

    try:
        translator = Translator()
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            lambda: translator.translate(text, src=src_code, dest=dest_code)
        )
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {e}"


async def LangDetect(text: str, set: str = "all") -> str:
    """
    Асинхронно визначає мову тексту.
    set='lang'       — повертає тільки мову
    set='confidence' — повертає тільки коефіцієнт довіри
    set='all'        — повертає мову і коефіцієнт довіри
    """
    try:
        translator = Translator()
        loop = asyncio.get_event_loop()
        detected = await loop.run_in_executor(None, translator.detect, text)

        if set == "lang":
            return detected.lang
        elif set == "confidence":
            return str(detected.confidence)
        else:
            return f"lang={detected.lang}, confidence={detected.confidence}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"


async def CodeLang(lang: str) -> str:
    """
    Якщо передано код — повертає назву мови.
    Якщо передано назву — повертає код мови.
    """
    lang_lower = lang.lower()
    if lang_lower in CODE_TO_NAME:
        return CODE_TO_NAME[lang_lower].capitalize()
    if lang_lower in NAME_TO_CODE:
        return NAME_TO_CODE[lang_lower]
    return f"Помилка: мову '{lang}' не знайдено."


async def LanguageList(out: str = "screen", text: str = None) -> str:
    """
    Виводить таблицю всіх підтримуваних мов та їх кодів.
    Якщо передано text — додає колонку з перекладом.
    out='screen' — вивід на екран
    out='file'   — вивід у файл language_list.txt
    """
    try:
        rows = []
        header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}"
        separator = "-" * 60

        if text:
            header += f" {'Text':<30}"

        rows.append(header)
        rows.append(separator)

        translator = Translator()
        loop = asyncio.get_event_loop()

        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            row = f"{i:<5} {name.capitalize():<20} {code:<15}"
            if text:
                try:
                    result = await loop.run_in_executor(
                        None,
                        lambda c=code: translator.translate(text, dest=c).text
                    )
                    row += f" {result:<30}"
                except Exception:
                    row += f" {'Помилка':<30}"
            rows.append(row)

        output = "\n".join(rows)

        if out == "file":
            with open("language_list.txt", "w", encoding="utf-8") as f:
                f.write(output)
        else:
            print(output)

        return "Ok"
    except Exception as e:
        return f"Помилка: {e}"
