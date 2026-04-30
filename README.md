# ♠️ BlackJack Pro - Фінальний проєкт ♥️

<div align="center">
  
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Version](https://img.shields.io/badge/Version-1.0.0-orange.svg)

**Професійна консольна гра в BlackJack (21) з просунутою системою ставок, стратегіями, статистикою та збереженням даних**

</div>

---

## 📖 Опис проєкту

BlackJack Pro - це повноцінна реалізація популярної карткової гри "21" (Blackjack) з консольним інтерфейсом. Проєкт створено з дотриманням принципів чистого коду, патернів проєктування та технік рефакторингу.

### 🎯 Мета проєкту

- Навчитися слідувати принципам чистого коду
- Реалізувати потрібні патерни програмування
- Створити структурований, легко підтримуваний код

---

## 🚀 Функціонал

| Функція | Опис |
|---------|------|
| ✅ Повноцінна гра | Гра проти комп'ютера (дилера) за стандартними правилами |
| ✅ 7 стратегій ставок | Flat, Martingale, Fibonacci, D'Alembert, Percentage та інші |
| ✅ Підрахунок карт | Hi-Lo система для просунутих гравців |
| ✅ Базова стратегія | Математично оптимальні рішення для кожної ситуації |
| ✅ Збереження даних | SQLite база даних для статистики |
| ✅ Детальна статистика | Виграші, програші, прибуток, відсоток виграшів |
| ✅ Підтримка дій | Hit, Stand, Double, Surrender |
| ✅ Крос-платформність | Працює на Windows, Linux, Mac |

---



## 🛠️ Встановлення та запуск

### Вимоги

- Python 3.8 або вище
- Жодних додаткових бібліотек (лише стандартна бібліотека)

### Крок 1: Клонування репозиторію

```bash
git clone https://github.com/YOUR_USERNAME/blackjack-project.git
cd blackjack-project
Крок 2: Запуск гри
bash
# Основний запуск
python main.py

# Або напряму через консольний UI
python -m ui.console_ui

# З власним ім'ям гравця
python main.py --name "Ваше Ім'я"
Крок 3: Запуск тестів (опціонально)
bash
python -m unittest discover tests/
🎮 Як грати
Правила гри
Мета - набрати 21 очко або більше, ніж дилер, не перевищуючи 21

Значення карт:

2-10: за номіналом

J, Q, K: 10 очок

A: 1 або 11 очок (на ваш вибір)

Ігровий процес
text
1. ЗРОБІТЬ СТАВКУ
   ↓
2. ОТРИМАЙТЕ 2 КАРТИ
   ↓
3. ВИБЕРІТЬ ДІЮ:
   • Hit (H) - взяти ще карту
   • Stand (S) - зупинитися
   • Double (D) - подвоїти ставку (тільки 2 карти)
   • Surrender (U) - здатися (повертає 50% ставки)
   ↓
4. ХІД ДИЛЕРА (бере до 17+)
   ↓
5. ВИЗНАЧЕННЯ ПЕРЕМОЖЦЯ
   ↓
6. ВИПЛАТА ВИГРАШУ
Виплати
Ситуація	Виплата	Приклад (ставка $100)
Програш	0%	Втрата $100
Виграш	1:1	+
100
(
баланс
+
100(баланс+200)
Blackjack	3:2	+
150
(
баланс
+
150(баланс+250)
Нічия	Повернення ставки	±$0
```
# 🧹 Принципи програмування 
## DRY (Don't Repeat Yourself)	
Логіка підрахунку очок винесена в окремий клас	Hand.get_value()
## KISS (Keep It Simple, Stupid)	
Простий консольний інтерфейс, без зайвих абстракцій	ui/console_ui.py
## SRP (Single Responsibility)	
Кожен клас має одну відповідальність	Card, Hand, Deck, Player
### OCP (Open/Closed)	
Клас Player відкритий для розширення, закритий для змін	Player, HumanPlayer, Dealer
## LSP (Liskov Substitution)	
Всі підкласи Player можуть замінювати батьківський	HumanPlayer, Dealer, AIPlayer
## DIP (Dependency Inversion)	
GameEngine залежить від абстракцій, а не конкретних класів	GameEngine
# 🎨 Патерни проєктування 
## Singleton	DatabaseManager, ShoeManager	Єдиний екземпляр для роботи з БД та колодою
## Factory	DeckFactory, BettingStrategyFactory	Створення колод та стратегій
## Strategy	BettingStrategy та його реалізації	Різні алгоритми розрахунку ставок
## Observer	PlayerObserver	Сповіщення про зміну балансу
## State	GameState, GamePhase	Керування фазами гри
# 🔧 Техніки рефакторингу 
### Extract Method	Винесення логіки в окремі методи: _deal_initial_cards(), _player_turn(), _determine_winner()
### Rename Variable	Змістовні імена змінних замість a, b, temp
### Replace Magic Number	Винесення чисел у GameConstants
### Introduce Parameter Object	Використання @dataclass Card замість окремих параметрів
### Encapsulate Field	Всі поля приватні (_balance, _cards), доступ через методи
### Extract Class	Відокремлення Hand від Player, Shoe від Deck
###  Replace Conditional with Polymorphism	want_action() реалізований по-різному для гравця та дилера
# 📊 Статистика коду
## Підрахунок рядків коду
find . -name "*.py" -exec cat {} \; | wc -l

# Результат:
# СТАТИСТИКА РЯДКІВ КОДУ
##  450 рядків - ui/console_ui.py
##  380 рядків - game/engine.py
##  320 рядків - models/player.py
##  280 рядків - strategies/base_strategy.py
##  250 рядків - game/betting.py
##  200 рядків - database/db_manager.py
##  180 рядків - models/deck.py
##  150 рядків - models/hand.py
##  120 рядків - models/card.py
##  100 рядків - utils/helpers.py
##  80 рядків - constants.py
##  60 рядків - exceptions.py
##  50 рядків - config.py
##  40 рядків - main.py
# ЗАГАЛОМ: 2660 рядків коду

# 🗄️ Збереження даних
## Дані зберігаються в SQLite базі даних blackjack.db:

# Таблиці
### players	Інформація про гравців
### game_sessions	Ігрові сесії
### game_rounds	Результати кожного раунду
### player_stats	Статистика гравців
### settings	Налаштування гри

# 📈 Стратегії ставок
# Стратегія	Опис	Ризик
## Flat Betting	Фіксована ставка кожного раунду	Низький
## Martingale	Подвоєння після програшу	Високий
## Fibonacci	Ставки за числами Фібоначчі	Середній
## D'Alembert	+1 після програшу, -1 після виграшу	Низький
## Percentage	Фіксований % від балансу	Низький