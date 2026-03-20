"""
gtrans3.py — демонстрація роботи функцій з модуля gtrans3_module (googletrans 3.1.0a0).
Для запуску потрібен Python нижче 3.13 (наприклад у Docker контейнері з Python 3.12).
"""

import sys
from translation_package import NAME, AUTHOR

print("=" * 60)
print(f"Пакет : {NAME}")
print(f"Автор : {AUTHOR}")
print("Модуль: gtrans3_module (googletrans 3.1.0a0)")
print(f"Python: {sys.version}")
print("=" * 60)

if sys.version_info >= (3, 13):
    print("\nУвага: цей модуль не підтримує Python 3.13 і вище.")
    print("Запустіть програму у Docker контейнері з Python 3.12.")
else:
    from translation_package.gtrans3_module import TransLate, LangDetect, CodeLang, LanguageList

    text = "Доброго дня! Як справи?"

    print(f"\nОригінальний текст: {text}")

    print("\n--- LangDetect ---")
    print("set='all'       :", LangDetect(text, "all"))
    print("set='lang'      :", LangDetect(text, "lang"))
    print("set='confidence':", LangDetect(text, "confidence"))

    print("\n--- CodeLang ---")
    print("CodeLang('uk')       :", CodeLang("uk"))
    print("CodeLang('Ukrainian'):", CodeLang("Ukrainian"))
    print("CodeLang('fr')       :", CodeLang("fr"))
    print("CodeLang('French')   :", CodeLang("French"))

    print("\n--- TransLate ---")
    print("uk -> fr :", TransLate(text, "uk", "fr"))
    print("uk -> en :", TransLate(text, "uk", "en"))
    print("auto -> de:", TransLate(text, "auto", "de"))

    print("\n--- LanguageList (screen, перші 6) ---")
    from translation_package.gtrans3_module import LANGUAGES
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
