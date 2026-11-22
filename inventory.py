
# inventory.py

class Inventory:

    def __init__(self, max_slots, stack_limit, inventory_name):
        try:
            self.max_slots = max_slots
            self.stack_limit = stack_limit
            self.inventory_name = inventory_name
            self.items = {}

        except Exception as error:
            print(f"Помилка створення інвентаря: {error}")

    # Підрахунок використаних слотів
    def slots_used(self):
        try:
            total = 0

            for quantity in self.items.values():
                total += (quantity + self.stack_limit - 1) // self.stack_limit

            return total

        except Exception as error:
            print(f"Помилка підрахунку слотів: {error}")
            return 0

    # Додавання предметів
    def add_item(self, item, quantity=1):
        try:
            added = 0

            for _ in range(quantity):

                current_quantity = self.items.get(item, 0)

                # Перевіряємо, чи потрібен новий слот
                needs_new_slot = (
                    current_quantity % self.stack_limit == 0
                )

                if needs_new_slot and self.slots_used() >= self.max_slots:
                    break

                self.items[item] = current_quantity + 1
                added += 1

            return added

        except Exception as error:
            print(f"Помилка додавання предмета: {error}")
            return 0

    # Перевірка наявності предмета
    def has_item(self, item, quantity=1):
        try:
            return self.items.get(item, 0) >= quantity

        except Exception as error:
            print(f"Помилка перевірки предмета: {error}")
            return False

    # Видалення предметів
    def remove_item(self, item, quantity=1):
        try:
            if not self.has_item(item, quantity):
                return False

            self.items[item] -= quantity

            if self.items[item] <= 0:
                del self.items[item]

            return True

        except Exception as error:
            print(f"Помилка видалення предмета: {error}")
            return False

    # Перегляд інвентаря
    def show_inventory(self):
        try:
            print(f"\n===== {self.inventory_name} =====")

            if not self.items:
                print("Інвентар порожній!")

            else:
                for item, quantity in self.items.items():
                    print(
                        f"{item}: {quantity}/{self.stack_limit}"
                    )

            print(
                f"Зайнято слотів: {self.slots_used()}/{self.max_slots}"
            )

        except Exception as error:
            print(f"Помилка перегляду інвентаря: {error}")
