from encapsulation.football.project.player import Player
from typing import List


class Team:
    def __init__(self, name: str, rating: int):
        self.__name = name
        self.__rating = rating
        self.__palyers: List[Player] = []

    def add_player(self, player: Player) -> str:
        if player in self.__palyers:
            return f"Player {player.name} has already joined"

        self.__palyers.append(player)
        return f"Player {player.name} joined team {self.__name}"

    def remove_player(self, player_name: str) -> str or Player:
        try:
            player = next(filter(lambda p: p.name == player_name,self.__palyers))
        except StopIteration:
            return f"Player {player_name} not found"

        self.__palyers.remove(player)

        return player



