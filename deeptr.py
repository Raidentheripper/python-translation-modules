"""
deeptr.py — демонстрація роботи функцій з модуля deeptr_module (deep_translator).
"""

from translation_package import NAME, AUTHOR
from translation_package.deeptr_module import TransLate, LangDetect, CodeLang, LanguageList

print("=" * 60)
print(f"Пакет : {NAME}")
print(f"Автор : {AUTHOR}")
print("Модуль: deeptr_module (deep_translator)")
print("=" * 60)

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
from translation_package.deeptr_module import GOOGLE_LANGUAGES_TO_CODES
from deep_translator import GoogleTranslator
items = list(GOOGLE_LANGUAGES_TO_CODES.items())[:6]
print(f"{'N':<5} {'Language':<20} {'ISO-639 code':<15} {'Text':<30}")
print("-" * 70)
for i, (name, code) in enumerate(items, 1):
    try:
        translated = GoogleTranslator(source="auto", target=code).translate("Добрий день")
    except Exception:
        translated = "Помилка"
    print(f"{i:<5} {name.capitalize():<20} {code:<15} {translated:<30}")
print("Ok")
