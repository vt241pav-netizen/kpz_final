import sqlite3
import json
from typing import Optional, List, Dict, Any
from datetime import datetime
from contextlib import contextmanager
from constants import DB_CONFIG
from exceptions import DatabaseError

class DatabaseManager:
    
    _instance: Optional['DatabaseManager'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._connection = None
        self._connect()
        self._create_tables()
    
    def _connect(self) -> None:
        try:
            self._connection = sqlite3.connect(
                DB_CONFIG["database"],
                timeout=DB_CONFIG["timeout"],
                check_same_thread=DB_CONFIG["check_same_thread"]
            )
            self._connection.row_factory = sqlite3.Row
        except sqlite3.Error as e:
            raise DatabaseError(f"Помилка підключення до БД: {e}")
    
    @contextmanager
    def get_cursor(self):
        cursor = self._connection.cursor()
        try:
            yield cursor
            self._connection.commit()
        except Exception as e:
            self._connection.rollback()
            raise DatabaseError(f"Помилка виконання запиту: {e}")
        finally:
            cursor.close()
    
    def _create_tables(self) -> None:
        queries = [
            """
            CREATE TABLE IF NOT EXISTS players (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                total_games INTEGER DEFAULT 0,
                total_wins INTEGER DEFAULT 0,
                total_losses INTEGER DEFAULT 0,
                total_profit INTEGER DEFAULT 0,
                best_win INTEGER DEFAULT 0,
                worst_loss INTEGER DEFAULT 0
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS game_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER,
                start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
                end_time DATETIME,
                initial_balance INTEGER,
                final_balance INTEGER,
                rounds_played INTEGER,
                FOREIGN KEY (player_id) REFERENCES players(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS game_rounds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER,
                round_number INTEGER,
                player_hand TEXT,
                dealer_hand TEXT,
                player_value INTEGER,
                dealer_value INTEGER,
                bet INTEGER,
                result TEXT,
                profit INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (session_id) REFERENCES game_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS player_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER,
                stat_type TEXT,
                stat_value INTEGER,
                date DATE DEFAULT CURRENT_DATE,
                FOREIGN KEY (player_id) REFERENCES players(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
        ]
        
        with self.get_cursor() as cursor:
            for query in queries:
                cursor.execute(query)
    
    def get_or_create_player(self, name: str) -> int:
        with self.get_cursor() as cursor:
            cursor.execute("SELECT id FROM players WHERE name = ?", (name,))
            row = cursor.fetchone()
            
            if row:
                return row["id"]
            
            cursor.execute(
                "INSERT INTO players (name) VALUES (?)",
                (name,)
            )
            return cursor.lastrowid
    
    def start_session(self, player_id: int, initial_balance: int) -> int:
        with self.get_cursor() as cursor:
            cursor.execute(
                """INSERT INTO game_sessions 
                   (player_id, initial_balance) VALUES (?, ?)""",
                (player_id, initial_balance)
            )
            return cursor.lastrowid
    
    def end_session(self, session_id: int, final_balance: int, rounds_played: int) -> None:
        with self.get_cursor() as cursor:
            cursor.execute(
                """UPDATE game_sessions 
                   SET end_time = CURRENT_TIMESTAMP, 
                       final_balance = ?, 
                       rounds_played = ?
                   WHERE id = ?""",
                (final_balance, rounds_played, session_id)
            )
    
    def save_round(self, session_id: int, round_data: Dict[str, Any]) -> None:
        with self.get_cursor() as cursor:
            cursor.execute(
                """INSERT INTO game_rounds 
                   (session_id, round_number, player_hand, dealer_hand, 
                    player_value, dealer_value, bet, result, profit)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    session_id,
                    round_data["round_number"],
                    round_data["player_hand"],
                    round_data["dealer_hand"],
                    round_data["player_value"],
                    round_data["dealer_value"],
                    round_data["bet"],
                    round_data["result"],
                    round_data.get("profit", 0)
                )
            )
    
    def update_player_stats(self, player_id: int, result: str, profit: int) -> None:
        with self.get_cursor() as cursor:
            cursor.execute(
                "SELECT total_games, total_wins, total_losses, total_profit, best_win, worst_loss FROM players WHERE id = ?",
                (player_id,)
            )
            stats = cursor.fetchone()
            
            if stats:
                total_games = stats["total_games"] + 1
                total_wins = stats["total_wins"] + (1 if result == "win" else 0)
                total_losses = stats["total_losses"] + (1 if result == "loss" else 0)
                total_profit = stats["total_profit"] + profit
                best_win = max(stats["best_win"], profit if profit > 0 else 0)
                worst_loss = min(stats["worst_loss"], profit if profit < 0 else 0)
                
                cursor.execute(
                    """UPDATE players 
                       SET total_games = ?, total_wins = ?, total_losses = ?,
                           total_profit = ?, best_win = ?, worst_loss = ?
                       WHERE id = ?""",
                    (total_games, total_wins, total_losses, total_profit, best_win, worst_loss, player_id)
                )
    
    def get_player_history(self, player_id: int, limit: int = 10) -> List[Dict]:
        with self.get_cursor() as cursor:
            cursor.execute(
                """SELECT * FROM game_rounds 
                   WHERE session_id IN (SELECT id FROM game_sessions WHERE player_id = ?)
                   ORDER BY timestamp DESC LIMIT ?""",
                (player_id, limit)
            )
            return [dict(row) for row in cursor.fetchall()]
    
    def get_statistics(self, player_id: int) -> Dict:
        with self.get_cursor() as cursor:
            cursor.execute("SELECT * FROM players WHERE id = ?", (player_id,))
            player = cursor.fetchone()
            
            if not player:
                return {}
            
            cursor.execute(
                """SELECT 
                    COUNT(*) as total_rounds,
                    SUM(CASE WHEN result = 'win' THEN 1 ELSE 0 END) as wins,
                    SUM(CASE WHEN result = 'loss' THEN 1 ELSE 0 END) as losses,
                    SUM(CASE WHEN result = 'push' THEN 1 ELSE 0 END) as pushes,
                    SUM(profit) as total_profit,
                    AVG(profit) as avg_profit,
                    MAX(profit) as max_profit,
                    MIN(profit) as min_profit
                FROM game_rounds 
                WHERE session_id IN (SELECT id FROM game_sessions WHERE player_id = ?)""",
                (player_id,)
            )
            stats = cursor.fetchone()
            
            return {
                "player_name": player["name"],
                "total_games": player["total_games"],
                "total_rounds": stats["total_rounds"] or 0,
                "wins": stats["wins"] or 0,
                "losses": stats["losses"] or 0,
                "pushes": stats["pushes"] or 0,
                "total_profit": stats["total_profit"] or 0,
                "avg_profit": round(stats["avg_profit"] or 0, 2),
                "max_profit": stats["max_profit"] or 0,
                "min_profit": stats["min_profit"] or 0,
                "best_win": player["best_win"],
                "worst_loss": player["worst_loss"],
                "win_rate": round((stats["wins"] or 0) / max(stats["total_rounds"], 1) * 100, 2)
            }
    
    def save_setting(self, key: str, value: Any) -> None:
        with self.get_cursor() as cursor:
            cursor.execute(
                """INSERT INTO settings (key, value, updated_at) 
                   VALUES (?, ?, CURRENT_TIMESTAMP)
                   ON CONFLICT(key) DO UPDATE SET value = ?, updated_at = CURRENT_TIMESTAMP""",
                (key, json.dumps(value), json.dumps(value))
            )
    
    def get_setting(self, key: str, default: Any = None) -> Any:
        with self.get_cursor() as cursor:
            cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
            row = cursor.fetchone()
            if row:
                return json.loads(row["value"])
            return default
    
    def close(self) -> None:
        if self._connection:
            self._connection.close()