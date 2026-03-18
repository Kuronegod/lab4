from boiko_trans import mod_deep

print("--- Тест mod_deep ---")
txt = "Кібербезпека - це круто."
print("Переклад:", mod_deep.TransLate(txt, 'uk', 'en'))
print("Детект:", mod_deep.LangDetect(txt, 'all'))
print("Код:", mod_deep.CodeLang("uk"))