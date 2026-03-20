"""
Модуль 2: функції перекладу на базі googletrans 3.1.0a0
Працює тільки з Python нижче 3.13.
"""

import sys

# Перевірка версії Python
if sys.version_info >= (3, 13):
    print("Увага: цей модуль не підтримує Python 3.13 і вище.")
    print("Використовуйте gtrans4_module або deeptr_module.")
else:
    from googletrans import Translator, LANGUAGES

    CODE_TO_NAME = {code: name for code, name in LANGUAGES.items()}
    NAME_TO_CODE = {name.lower(): code for code, name in LANGUAGES.items()}

    def _resolve_code(lang: str):
        lang_lower = lang.lower()
        if lang_lower in CODE_TO_NAME:
            return lang_lower
        if lang_lower in NAME_TO_CODE:
            return NAME_TO_CODE[lang_lower]
        return None

    def TransLate(text: str, src: str, dest: str) -> str:
        """
        Перекладає текст з мови src на мову dest.
        src може бути 'auto' для автоматичного визначення.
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
            result = translator.translate(text, src=src_code, dest=dest_code)
            return result.text
        except Exception as e:
            return f"Помилка перекладу: {e}"

    def LangDetect(text: str, set: str = "all") -> str:
        """
        Визначає мову тексту.
        set='lang'       — тільки мова
        set='confidence' — тільки коефіцієнт довіри
        set='all'        — мова і коефіцієнт довіри
        """
        try:
            translator = Translator()
            detected = translator.detect(text)
            if set == "lang":
                return detected.lang
            elif set == "confidence":
                return str(detected.confidence)
            else:
                return f"lang={detected.lang}, confidence={detected.confidence}"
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
            translator = Translator()
            header = f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}"
            separator = "-" * 60
            rows = [header, separator]

            if text:
                header += f" {'Text':<30}"

            for i, (code, name) in enumerate(LANGUAGES.items(), 1):
                row = f"{i:<5} {name.capitalize():<20} {code:<15}"
                if text:
                    try:
                        translated = translator.translate(text, dest=code).text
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
