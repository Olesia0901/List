print("---Робота із списками в Python---")

# Введення списку цілих чисел через пробіл
input_string = input("Введіть цілі числа через пробіл: ")
# 2. Перетворення рядка на список цілих чисел
user_list = [int(item) for item in input_string.split()]

# 3. Фільтрація: залишаємо тільки ті, що зустрічаються один раз (list.count == 1)
unique_elements = [x for x in user_list if user_list.count(x) == 1]

# 4. Виведення результату
print("Елементи, що зустрічаються один раз:", unique_elements)