
# alchemy.py

from data import POTION_RECIPES, POTION_PRICES


# Перегляд усіх рецептів
def show_recipes():
    try:
        print("\n========== КНИГА РЕЦЕПТІВ ==========")

        for number, (potion, ingredients) in enumerate(
            POTION_RECIPES.items(), start=1
        ):
            print(f"\n{number}. {potion}")

            for ingredient in ingredients:
                print(f"   - {ingredient}")

            print(f"   Ціна: {POTION_PRICES[potion]} золотих")

    except Exception as error:
        print(f"Помилка відкриття книги рецептів: {error}")


# Створення зілля
def craft_potion(number, ingredient_inventory, potion_inventory):
    try:
        potions = list(POTION_RECIPES.keys())

        if number < 1 or number > len(potions):
            print("Такого рецепта не існує!")
            return False

        potion = potions[number - 1]
        recipe = POTION_RECIPES[potion]

        # Перевірка наявності всіх інгредієнтів
        for ingredient in recipe:

            if not ingredient_inventory.has_item(ingredient):
                print(f"Не вистачає інгредієнта: {ingredient}")
                return False

        # Перевіряємо можливість додавання зілля
        added = potion_inventory.add_item(potion)

        if added == 0:
            print("Інвентар зіль заповнений!")
            return False

        # Забираємо використані інгредієнти
        for ingredient in recipe:
            ingredient_inventory.remove_item(ingredient)

        print(f"\nУспішно створено: {potion}!")
        print(f"Можна продати за {POTION_PRICES[potion]} золотих.")

        return True

    except Exception as error:
        print(f"Помилка створення зілля: {error}")
        return False


# Продаж усіх готових зіль
def sell_potions(potion_inventory):
    try:
        total_money = 0

        if not potion_inventory.items:
            print("\nНемає зіль для продажу!")
            return 0

        print("\n========== ПРОДАЖ ЗІЛЬ ==========")

        for potion, quantity in list(
            potion_inventory.items.items()
        ):
            price = POTION_PRICES[potion]
            earned = price * quantity

            total_money += earned

            print(
                f"{potion} x{quantity} = {earned} золотих"
            )

            potion_inventory.remove_item(potion, quantity)

        print(f"\nЗагальний заробіток: {total_money} золотих!")

        return total_money

    except Exception as error:
        print(f"Помилка продажу зіль: {error}")
        return 0
