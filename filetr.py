"""
filetr.py — програма для перекладу тексту з файлу.
Читає налаштування з конфігураційного файлу config.json.
"""

import json
import os
import re
import asyncio
from translation_package import NAME, AUTHOR

CONFIG_FILE = "config.json"


def read_config(config_file: str) -> dict | None:
    """Читає конфігураційний файл JSON."""
    try:
        with open(config_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Помилка: конфігураційний файл '{config_file}' не знайдено.")
        return None
    except json.JSONDecodeError as e:
        print(f"Помилка читання конфігураційного файлу: {e}")
        return None


def read_text_file(filename: str, max_sentences: int) -> tuple | None:
    """
    Читає текст з файлу до досягнення max_sentences речень або кінця файлу.
    Повертає кортеж (текст, кількість речень) або None у разі помилки.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            full_text = f.read().strip()

        file_size = os.path.getsize(filename)
        char_count = len(full_text)

        sentences = re.split(r'(?<=[.!?])\s+', full_text)
        sentences = [s.strip() for s in sentences if s.strip()]
        total_sentences = len(sentences)

        # Беремо тільки потрібну кількість речень
        selected = sentences[:max_sentences]
        selected_text = " ".join(selected)

        return full_text, selected_text, selected, file_size, char_count, total_sentences
    except FileNotFoundError:
        return None


async def translate_with_module(module_name: str, text: str, lang: str) -> str:
    """Викликає TransLate з потрібного модуля пакету."""
    if module_name == "gtrans4_module":
        from translation_package.gtrans4_module import TransLate, LangDetect
        lang_info = await LangDetect(text, "all")
        translation = await TransLate(text, "auto", lang)
    elif module_name == "gtrans3_module":
        import sys
        if sys.version_info >= (3, 13):
            return "Помилка: gtrans3_module не підтримує Python 3.13+"
        from translation_package.gtrans3_module import TransLate, LangDetect
        lang_info = LangDetect(text, "all")
        translation = TransLate(text, "auto", lang)
    elif module_name == "deeptr_module":
        from translation_package.deeptr_module import TransLate, LangDetect
        lang_info = LangDetect(text, "all")
        translation = TransLate(text, "auto", lang)
    else:
        return f"Помилка: модуль '{module_name}' не знайдено."

    return translation


async def get_lang_info(module_name: str, text: str) -> str:
    """Визначає мову тексту через вказаний модуль."""
    try:
        if module_name == "gtrans4_module":
            from translation_package.gtrans4_module import LangDetect
            return await LangDetect(text, "all")
        elif module_name == "gtrans3_module":
            from translation_package.gtrans3_module import LangDetect
            return LangDetect(text, "all")
        elif module_name == "deeptr_module":
            from translation_package.deeptr_module import LangDetect
            return LangDetect(text, "all")
    except Exception as e:
        return f"Помилка: {e}"


async def main():
    print("=" * 60)
    print(f"Пакет : {NAME}")
    print(f"Автор : {AUTHOR}")
    print("=" * 60)

    # Читаємо конфігураційний файл
    config = read_config(CONFIG_FILE)
    if config is None:
        return

    filename = config.get("filename", "")
    language = config.get("language", "en")
    module_name = config.get("module", "gtrans4_module")
    output = config.get("output", "screen")
    max_sentences = config.get("sentences", 5)

    # Читаємо файл з текстом
    result = read_text_file(filename, max_sentences)
    if result is None:
        print(f"Помилка: файл '{filename}' не знайдено.")
        return

    full_text, selected_text, sentences, file_size, char_count, total_sentences = result

    # Виводимо інформацію про файл
    print(f"\nФайл           : {filename}")
    print(f"Розмір файлу   : {file_size} байт")
    print(f"Кількість символів: {char_count}")
    print(f"Кількість речень  : {total_sentences}")

    lang_info = await get_lang_info(module_name, full_text)
    print(f"Мова тексту    : {lang_info}")

    print(f"\nВикористовується модуль : {module_name}")
    print(f"Кількість речень для перекладу: {len(sentences)}")
    print(f"\nОбраний текст:\n{selected_text}")

    # Перекладаємо текст
    translation = await translate_with_module(module_name, selected_text, language)

    # Визначаємо назву мови перекладу
    if module_name == "gtrans4_module":
        from translation_package.gtrans4_module import CodeLang
        lang_name = await CodeLang(language)
    else:
        from translation_package.deeptr_module import CodeLang
        lang_name = CodeLang(language)

    # Виводимо результат
    if output == "screen":
        print(f"\nМова перекладу : {lang_name} ({language})")
        print(f"Модуль         : {module_name}")
        print(f"\nПереклад:\n{translation}")
    elif output == "file":
        lang_code = language if len(language) <= 3 else language[:2]
        out_filename = f"{os.path.splitext(filename)[0]}_{lang_code}.txt"
        try:
            with open(out_filename, "w", encoding="utf-8") as f:
                f.write(f"Мова перекладу: {lang_name} ({language})\n")
                f.write(f"Модуль: {module_name}\n\n")
                f.write(translation)
            print(f"\nОk — результат збережено у файл '{out_filename}'")
        except Exception as e:
            print(f"Помилка збереження файлу: {e}")


asyncio.run(main())
