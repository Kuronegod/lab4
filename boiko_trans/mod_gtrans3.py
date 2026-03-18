import sys
from googletrans import Translator, LANGUAGES

def check_version():
    if sys.version_info >= (3, 13):
        print("Помилка: Цей модуль не підтримує Python 3.13 або вище!")
        return False
    return True

def TransLate(text: str, scr: str, dest: str) -> str:
    if not check_version(): return "Помилка версії Python"
    try:
        tr = Translator()
        res = tr.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e: return f"Помилка: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    if not check_version(): return "Помилка версії Python"
    try:
        tr = Translator()
        res = tr.detect(text)
        if set == "lang": return res.lang
        if set == "confidence": return str(res.confidence)
        return f"Language: {res.lang}, Confidence: {res.confidence}"
    except Exception as e: return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES: return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang: return code
    return "Помилка: мову не знайдено"