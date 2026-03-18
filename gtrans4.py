import asyncio
import sys
from boiko_trans import mod_gtrans4

if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

async def main():
    print("--- Тест mod_gtrans4 ---")
    txt = "Сьогодні чудовий день."
    print("Переклад:", await mod_gtrans4.TransLate(txt, 'uk', 'en'))
    print("Детект:", await mod_gtrans4.LangDetect(txt, 'all'))
    print("Код:", mod_gtrans4.CodeLang("uk"))

if __name__ == "__main__":
    asyncio.run(main())