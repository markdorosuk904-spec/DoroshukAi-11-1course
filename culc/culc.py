print("калькулятор путешественика")
print("расчет суммы расходов")
a = int(input("введите первый расход"))
b = int(input("введите второй расход"))
print("сумма расходов:")
while True:

    print("расчет стоимости поездки")
    days = int(input("введите количество дней поездки:"))
    print("распределение бюджета")
    s = a + b
    p = a * b
    d = a / b
    cel = a // b
    o = a % b
    st = a ** b
    v = a - b 
    print(s)
    print(p)
    print(d)
    print(cel)
    print(o)
    print(st)
    print(v)
    if s > 10000:
        print("бюджет поездки")
    if input('продолжить? (да/нет)'):
        break