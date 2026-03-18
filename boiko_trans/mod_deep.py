from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def TransLate(text: str, scr: str, dest: str) -> str:
    try: return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e: return f"Помилка: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        langs = detect_langs(text)
        primary = langs[0]
        if set == "lang": return primary.lang
        if set == "confidence": return str(primary.prob)
        return f"Language: {primary.lang}, Confidence: {primary.prob}"
    except Exception as e: return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
    lang = lang.lower()
    if lang in langs_dict.values():
        for name, code in langs_dict.items():
            if code == lang: return name.capitalize()
    if lang in langs_dict: return langs_dict[lang]
    return "Помилка: мову не знайдено"