"""
gtrans4.py — демонстрація роботи функцій з модуля gtrans4_module (googletrans 4.0.0rc1).
"""

import asyncio
from translation_package import NAME, AUTHOR
from translation_package.gtrans4_module import TransLate, LangDetect, CodeLang, LanguageList

print("=" * 60)
print(f"Пакет : {NAME}")
print(f"Автор : {AUTHOR}")
print("Модуль: gtrans4_module (googletrans 4.0.0rc1)")
print("=" * 60)


async def main():
    text = "Доброго дня! Як справи?"

    print(f"\nОригінальний текст: {text}")

    # Демонстрація LangDetect
    print("\n--- LangDetect ---")
    print("set='all'       :", await LangDetect(text, "all"))
    print("set='lang'      :", await LangDetect(text, "lang"))
    print("set='confidence':", await LangDetect(text, "confidence"))

    # Демонстрація CodeLang
    print("\n--- CodeLang ---")
    print("CodeLang('uk')      :", await CodeLang("uk"))
    print("CodeLang('Ukrainian'):", await CodeLang("Ukrainian"))
    print("CodeLang('fr')      :", await CodeLang("fr"))
    print("CodeLang('French')  :", await CodeLang("French"))

    # Демонстрація TransLate
    print("\n--- TransLate ---")
    print("uk -> fr :", await TransLate(text, "uk", "fr"))
    print("uk -> en :", await TransLate(text, "uk", "en"))
    print("auto -> de:", await TransLate(text, "auto", "de"))

    # Демонстрація LanguageList (перші 6 мов — виводить на екран)
    print("\n--- LanguageList (screen, з перекладом 'Добрий день') ---")
    # Виводимо тільки перші 6 рядків для демонстрації
    from translation_package.gtrans4_module import LANGUAGES
    from googletrans import Translator
    items = list(LANGUAGES.items())[:6]
    translator = Translator()
    print(f"{'N':<5} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}")
    print("-" * 70)
    for i, (code, name) in enumerate(items, 1):
        try:
            translated = translator.translate("Добрий день", dest=code).text
        except Exception:
            translated = "Помилка"
        print(f"{i:<5} {name.capitalize():<20} {code:<15} {translated:<30}")
    print("Ok")


asyncio.run(main())
