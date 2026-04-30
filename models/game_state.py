
from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, List
from models.player import Player, Dealer
from models.deck import Shoe

class GamePhase(Enum):
    WAITING = "waiting"           
    BETTING = "betting"           
    DEALING = "dealing"          
    PLAYER_TURN = "player_turn"  
    DEALER_TURN = "dealer_turn"  
    RESOLVING = "resolving"      
    GAME_OVER = "game_over"      


@dataclass
class GameState:
    phase: GamePhase = GamePhase.WAITING
    round_number: int = 0
    current_player_index: int = 0
    current_hand_index: int = 0
    message: str = ""
    last_action: Optional[str] = None
    
    round_bets: dict = field(default_factory=dict)
    round_results: dict = field(default_factory=dict)
    
    def next_phase(self) -> None:
        phases = list(GamePhase)
        current_idx = phases.index(self.phase)
        if current_idx + 1 < len(phases):
            self.phase = phases[current_idx + 1]
    
    def reset_round(self) -> None:
        self.phase = GamePhase.BETTING
        self.current_player_index = 0
        self.current_hand_index = 0
        self.round_bets.clear()
        self.round_results.clear()
        self.last_action = None
    
    def is_round_active(self) -> bool:
        return self.phase not in [GamePhase.WAITING, GamePhase.GAME_OVER]