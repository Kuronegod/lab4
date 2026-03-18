import json
import os
from boiko_trans import mod_deep

def main():
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)
        
    filename = config["text_file"]
    if not os.path.exists(filename):
        print("Помилка: Файл не знайдено!")
        return

    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    sentences = [s.strip() + "." for s in text.split('.') if s.strip()]
    
    print(f"Файл: {filename}")
    print(f"Розмір: {os.path.getsize(filename)} байт")
    print(f"Символів: {len(text)}")
    print(f"Речень: {len(sentences)}")
    print(f"Мова: {mod_deep.LangDetect(text, 'lang')}")
    print("=" * 40)

    text_to_translate = " ".join(sentences[:config["max_sentences"]])
    translated = mod_deep.TransLate(text_to_translate, 'auto', config["target_language"])
    
    if config["output"] == "screen":
        print(f"Мова перекладу: {config['target_language']}")
        print(f"Модуль: {config['module']}")
        print(f"Текст:\n{translated}")
    else:
        out_name = f"{filename.split('.')[0]}_{config['target_language']}.txt"
        with open(out_name, "w", encoding="utf-8") as f: f.write(translated)
        print("Ok")

if __name__ == "__main__":
    main()