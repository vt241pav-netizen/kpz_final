
class BlackJackException(Exception):
    pass

class InsufficientFundsError(BlackJackException):
    def __init__(self, balance: int, required: int):
        self.balance = balance
        self.required = required
        super().__init__(f"Недостатньо коштів! Баланс: ${balance}, необхідно: ${required}")

class InvalidBetError(BlackJackException):
    def __init__(self, bet: int, min_bet: int, max_bet: int):
        self.bet = bet
        self.min_bet = min_bet
        self.max_bet = max_bet
        super().__init__(f"Ставка ${bet} має бути між ${min_bet} та ${max_bet}")

class GameOverError(BlackJackException):
    pass

class DeckEmptyError(BlackJackException):
    pass

class InvalidActionError(BlackJackException):
    def __init__(self, action: str, available_actions: list):
        self.action = action
        self.available_actions = available_actions
        super().__init__(f"Неправильна дія '{action}'. Доступно: {available_actions}")

class CardNotFoundError(BlackJackException):
    pass

class DatabaseError(BlackJackException):
    pass

class StrategyError(BlackJackException):
    pass