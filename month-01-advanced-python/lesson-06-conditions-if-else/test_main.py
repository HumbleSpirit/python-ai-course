# Проверка занятия 6: python test_lesson.py
# Тесты проверяют логику условий на примерах.
def ticket_price(age):
    return 12 if age >= 18 else 7
def weather(temp):
    if temp < 0: return "Мороз, шапка!"
    elif temp <= 15: return "Прохладно"
    else: return "Тепло"
assert ticket_price(30) == 12
assert ticket_price(11) == 7
assert ticket_price(18) == 12
assert weather(-5) == "Мороз, шапка!"
assert weather(10) == "Прохладно"
assert weather(25) == "Тепло"
print("Все тесты пройдены ✅")
