
from game import Game


def main():
    try:
        game = Game()
        game.run()

    except Exception as error:
        print(f"Помилка запуску програми: {error}")


if __name__ == "__main__":
    main()
