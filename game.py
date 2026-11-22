
# game.py

from inventory import Inventory
from data import get_daily_ingredients
from alchemy import show_recipes, craft_potion, sell_potions


class Game:

    def __init__(self):
        try:
            self.day = 1
            self.max_days = 12
            self.money = 0
            self.target_money = 500

            # Інвентар інгредієнтів
            self.ingredient_inventory = Inventory(
                max_slots=25,
                stack_limit=25,
                inventory_name="Інгредієнти"
            )

            # Інвентар зіль
            self.potion_inventory = Inventory(
                max_slots=10,
                stack_limit=10,
                inventory_name="Зілля"
            )

            self.running = True

        except Exception as error:
            print(f"Помилка створення гри: {error}")

    # Видача щоденних інгредієнтів
    def daily_reward(self):
        try:
            print("\n========== НОВИЙ ДЕНЬ ==========")

            ingredients = get_daily_ingredients()

            print("Ви отримали 5 інгредієнтів:")

            for ingredient in ingredients:
                added = self.ingredient_inventory.add_item(
                    ingredient
                )

                if added:
                    print(f"+ {ingredient}")
                else:
                    print(f"Немає місця для: {ingredient}")

        except Exception as error:
            print(f"Помилка видачі нагороди: {error}")

    # Перегляд статусу
    def show_status(self):
        try:
            print("\n========== СТАТУС АЛХІМІКА ==========")
            print(f"Ігровий день: {self.day}/{self.max_days}")
            print(f"Золото: {self.money}")
            print(f"Ціль: {self.target_money} золотих")

        except Exception as error:
            print(f"Помилка статусу: {error}")

    # Перегляд інвентарів
    def show_inventories(self):
        try:
            self.ingredient_inventory.show_inventory()
            self.potion_inventory.show_inventory()

        except Exception as error:
            print(f"Помилка перегляду інвентаря: {error}")

    # Створення зілля
    def make_potion(self):
        try:
            from data import POTIONS

            print("\n========== СТВОРЕННЯ ЗІЛЛЯ ==========")

            for number, potion in enumerate(POTIONS, start=1):
                print(f"{number}. {potion}")

            try:
                number = int(input("\nОберіть номер рецепта: "))

            except ValueError:
                print("Потрібно ввести число!")
                return

            craft_potion(
                number,
                self.ingredient_inventory,
                self.potion_inventory
            )

        except Exception as error:
            print(f"Помилка створення зілля: {error}")

    # Завершення ігрового дня
    def end_day(self):
        try:
            print("\n========== КІНЕЦЬ ДНЯ ==========")

            if self.potion_inventory.items:

                answer = input(
                    "Бажаєте продати всі зілля? (так/ні): "
                ).strip().lower()

                if answer in ["так", "т", "yes", "y"]:
                    earned = sell_potions(
                        self.potion_inventory
                    )

                    self.money += earned

                else:
                    print("Зілля залишилися у вашому інвентарі.")

            else:
                print("Немає зіль для продажу!")

            self.show_status()

            self.day += 1

        except Exception as error:
            print(f"Помилка завершення дня: {error}")

    # Перевірка перемоги або поразки
    def check_result(self):
        try:
            if self.money >= self.target_money:

                print("\n" + "=" * 45)
                print("ВІТАЄМО! ВИ ПЕРЕМОГЛИ!")
                print("Ви стали найкращим алхіміком королівства!")
                print(f"Ваш заробіток: {self.money} золотих.")
                print("=" * 45)

                self.running = False
                return True

            if self.day > self.max_days:

                print("\n" + "=" * 45)
                print("ГРУ ЗАВЕРШЕНО! ВИ ПРОГРАЛИ!")
                print("Ви не виконали завдання короля.")
                print(f"Ваш заробіток: {self.money} золотих.")
                print(f"Необхідно було: {self.target_money} золотих.")
                print("=" * 45)

                self.running = False
                return True

            return False

        except Exception as error:
            print(f"Помилка перевірки результату: {error}")
            return False

    # Головне меню
    def menu(self):
        try:
            print("\n========== ALCHEMIST RPG ==========")
            print("1. Переглянути інвентар")
            print("2. Переглянути книгу рецептів")
            print("3. Створити зілля")
            print("4. Завершити ігровий день")
            print("5. Переглянути статус")
            print("6. Вийти з гри")

            choice = input("\nВаш вибір: ").strip()

            if choice == "1":
                self.show_inventories()

            elif choice == "2":
                show_recipes()

            elif choice == "3":
                self.make_potion()

            elif choice == "4":
                self.end_day()

            elif choice == "5":
                self.show_status()

            elif choice == "6":
                print("Ви покинули гру.")
                self.running = False

            else:
                print("Невірний пункт меню!")

        except Exception as error:
            print(f"Помилка меню: {error}")

    # Основний ігровий цикл
    def run(self):
        try:
            print("=" * 45)
            print("       ALCHEMIST: ШЛЯХ АЛХІМІКА")
            print("=" * 45)

            print("\nВи — молодий алхімік.")
            print("Ваше завдання — заробити 500 золотих за 12 днів.")
            print("Щодня ви отримуватимете 5 інгредієнтів.")
            print("Створюйте зілля та продавайте їх!")

            while self.running:

                if self.check_result():
                    break

                # Видача нагороди на початку дня
                self.daily_reward()

                current_day = self.day

                # Гравець грає протягом поточного дня
                while self.running and self.day == current_day:
                    self.menu()

                # Перевірка результату після завершення дня
                if self.running:
                    self.check_result()

        except KeyboardInterrupt:
            print("\nГру перервано користувачем.")

        except Exception as error:
            print(f"Критична помилка гри: {error}")
