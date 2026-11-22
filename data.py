
# data.py

import random


# 20 основних видів інгредієнтів
BASE_INGREDIENTS = [
    "Корінь", "Листок", "Квітка", "Гриб", "Кристал",
    "Камінь", "Пелюстка", "Насіння", "Плід", "Пилок",
    "Трава", "Мох", "Кора", "Жила", "Пір'я",
    "Луска", "Павутина", "Смола", "Мінерал", "Есенція"
]

# 10 характеристик для створення назв
INGREDIENT_MODIFIERS = [
    "Місячний", "Сонячний", "Темний", "Світлий",
    "Магічний", "Стародавній", "Рідкісний",
    "Зачарований", "Крижаний", "Вогняний"
]

# Генеруємо 200 унікальних інгредієнтів
INGREDIENTS = []

for modifier in INGREDIENT_MODIFIERS:
    for ingredient in BASE_INGREDIENTS:
        INGREDIENTS.append(f"{modifier} {ingredient}")


# 50 видів зіль
POTION_TYPES = [
    "Зілля здоров'я",
    "Зілля сили",
    "Зілля швидкості",
    "Зілля захисту",
    "Зілля мудрості",
    "Зілля невидимості",
    "Зілля удачі",
    "Зілля енергії",
    "Зілля вогню",
    "Зілля льоду"
]

POTION_MODIFIERS = [
    "Мале", "Звичайне", "Покращене",
    "Магічне", "Легендарне"
]

POTIONS = []

for potion_type in POTION_TYPES:
    for modifier in POTION_MODIFIERS:
        POTIONS.append(f"{modifier} {potion_type}")


# Створюємо рецепти: 4 інгредієнти на одне зілля
POTION_RECIPES = {}

for index, potion in enumerate(POTIONS):
    start = index * 4
    POTION_RECIPES[potion] = INGREDIENTS[start:start + 4]


# Ціна кожного зілля
POTION_PRICES = {}

for index, potion in enumerate(POTIONS):
    POTION_PRICES[potion] = 20 + index * 5


# Видача 5 випадкових інгредієнтів
def get_daily_ingredients():
    try:
        return random.choices(INGREDIENTS, k=5)

    except Exception as error:
        print(f"Помилка видачі інгредієнтів: {error}")
        return []
