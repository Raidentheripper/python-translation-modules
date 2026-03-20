"""
Модуль 3: функції перекладу на базі deep_translator та langdetect.
"""

from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES

DetectorFactory.seed = 0

# Словники для конвертації між кодами та назвами мов
CODE_TO_NAME = {v: k for k, v in GOOGLE_LANGUAGES_TO_CODES.items()}
NAME_TO_CODE = {k.lower(): v for k, v in GOOGLE_LANGUAGES_TO_CODES.items()}


def _resolve_code(lang: str):
    """Конвертує назву або код мови в ISO-код."""
    lang_lower = lang.lower()
    if lang_lower in CODE_TO_NAME:
        return lang_lower
    if lang_lower in NAME_TO_CODE:
        return NAME_TO_CODE[lang_lower]
    return None


def TransLate(text: str, src: str, dest: str) -> str:
    """
    Перекладає текст з мови src на мову dest за допомогою deep_translator.
    src може бути 'auto' для автоматичного визначення мови.
    """
    dest_code = _resolve_code(dest)
    if dest_code is None:
        return f"Помилка: мову '{dest}' не знайдено."

    src_code = "auto" if src.lower() == "auto" else _resolve_code(src)
    if src_code is None:
        return f"Помилка: мову '{src}' не знайдено."

    try:
        translator = GoogleTranslator(source=src_code, target=dest_code)
        return translator.translate(text)
    except Exception as e:
        return f"Помилка перекладу: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    """
    Визначає мову тексту за допомогою langdetect.
    set='lang'       — тільки мова
    set='confidence' — тільки коефіцієнт довіри (langdetect не дає confidence, повертає 1.0)
    set='all'        — мова і коефіцієнт довіри
    """
    try:
        lang = detect(text)
        confidence = 1.0

        if set == "lang":
            return lang
        elif set == "confidence":
            return str(confidence)
        else:
            return f"lang={lang}, confidence={confidence}"
    except Exception as e:
        return f"Помилка визначення мови: {e}"


def CodeLang(lang: str) -> str:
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


def LanguageList(out: str = "screen", text: str = None) -> str:
    """
    Виводить таблицю всіх підтримуваних мов.
    out='screen' — вивід на екран
    out='file'   — вивід у файл language_list.txt
    """
    try:
        header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}"
        separator = "-" * 60
        rows = [header, separator]

        for i, (name, code) in enumerate(GOOGLE_LANGUAGES_TO_CODES.items(), 1):
            row = f"{i:<5} {name.capitalize():<20} {code:<15}"
            if text:
                try:
                    translator = GoogleTranslator(source="auto", target=code)
                    translated = translator.translate(text)
                    row += f" {translated:<30}"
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
