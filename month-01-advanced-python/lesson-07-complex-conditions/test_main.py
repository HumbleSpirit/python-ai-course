# Проверка занятия 7: python test_main.py
# Тесты проверяют логику сложных условий на примерах, включая границы.
def ticket(age):
    if age < 7:
        return "Бесплатно"
    elif age >= 7 and age <= 17:
        return "Школьный билет: 5 €"
    else:
        return "Взрослый билет: 12 €"

def walk(temp, rain):
    if temp >= 15 and rain == "нет":
        return "Идём гулять"
    else:
        return "Остаёмся дома"

def is_weekend(day):
    return day == "суббота" or day == "воскресенье"

assert ticket(5) == "Бесплатно"
assert ticket(7) == "Школьный билет: 5 €"
assert ticket(11) == "Школьный билет: 5 €"
assert ticket(17) == "Школьный билет: 5 €"
assert ticket(18) == "Взрослый билет: 12 €"
assert walk(20, "нет") == "Идём гулять"
assert walk(20, "да") == "Остаёмся дома"
assert walk(10, "нет") == "Остаёмся дома"
assert is_weekend("суббота") == True
assert is_weekend("воскресенье") == True
assert is_weekend("вторник") == False
assert (not is_weekend("вторник")) == True
print("Все тесты пройдены ✅")
