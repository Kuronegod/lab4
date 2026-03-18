import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        res = translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return f"Помилка: {e}"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        res = translator.detect(text)
        if set == "lang": return res.lang
        if set == "confidence": return str(res.confidence)
        return f"Language: {res.lang}, Confidence: {res.confidence}"
    except Exception as e:
        return f"Помилка: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES: return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang: return code
    return "Помилка: мову не знайдено"

async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        lines = [f"{'N':<4} | {'Language':<20} | {'ISO-639':<10} | {'Text' if text else ''}"]
        lines.append("-" * 60)
        
        for i, (code, name) in enumerate(list(LANGUAGES.items())[:10], 1):
            translated = ""
            if text:
                res = translator.translate(text, src='auto', dest=code)
                translated = res.text
            lines.append(f"{i:<4} | {name.capitalize():<20} | {code:<10} | {translated}")
            
        result = "\n".join(lines)
        if out == "screen": 
            print(result)
        elif out == "file":
            with open("lang_list.txt", "w", encoding="utf-8") as f: 
                f.write(result)
        return "Ok"
    except Exception as e: 
        return f"Помилка: {e}"