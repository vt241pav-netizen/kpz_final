
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="BlackJack Game")
    parser.add_argument(
        "--mode", "-m",
        choices=["console", "gui"],
        default="console",
        help="Режим гри: console (консоль) або gui (графічний)"
    )
    parser.add_argument(
        "--name", "-n",
        type=str,
        default="Гравець",
        help="Ім'я гравця"
    )
    
    args = parser.parse_args()
    
    if args.mode == "gui":
        try:
            from ui.gui import BlackJackGUI
            print("Запуск графічного інтерфейсу...")
            game = BlackJackGUI()
            game.run()
        except ImportError as e:
            print(f"Помилка: {e}")
            print("Графічний режим вимагає встановлення tkinter.")
            print("Запускаємо консольний режим...")
            from ui.console_ui import main as console_main
            console_main()
    else:
        from ui.console_ui import main as console_main
        console_main()


if __name__ == "__main__":
    main()