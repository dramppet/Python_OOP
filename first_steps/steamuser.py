class SteamUser:
    def __init__(self, username: str, games: list[str]) -> None:
        self.username = username
        self.games = games.copy()
        self.played_hours = 0

    def play(self, game: str, hours: int) -> str:
        if hours <= 0:
            raise ValueError('Hours must be positive')

        if self.has_game(game):
            self.played_hours += hours
            return f'{self.username} is playing {game}'

        return f'{game} is not in library'

    def buy_game(self, game: str) -> str:
        if not self.has_game(game):
            self.games.append(game)
            return f'{self.username} bought {game}'

        return f'{game} is already in your library'

    def has_game(self, game: str) -> bool:
        return game in self.games

    def remove_game(self, game: str) -> str:
        if self.has_game(game):
            self.games.remove(game)
            return f'{game} was removed from your library'

        return f'{game} is not in your library'

    def get_games_count(self) -> int:
        return len(self.games)

    def get_average_playtime(self) -> float:
        if not self.games:
            return 0.0

        return self.played_hours / self.get_games_count()

    def search_games(self, keyword: str) -> list[str]:
        return [
            game for game in self.games
            if keyword.casefold() in game.casefold()
        ]

    def get_sorted_games(self) -> list[str]:
        return sorted(self.games, key=str.casefold)

    def reset_playtime(self) -> None:
        self.played_hours = 0

    def change_username(self, new_username: str) -> None:
        new_username = new_username.strip()

        if not new_username:
            raise ValueError('Username must not be empty')

        if new_username.casefold() == self.username.casefold():
            raise ValueError('Username is already in use')

        self.username = new_username

    def status(self) -> str:
        return (
            f'{self.username} has {self.get_games_count()} games. '
            f'Total play time: {self.played_hours}'
        )

    def __str__(self) -> str:
        return self.status()

    def __repr__(self) -> str:
        return f'SteamUser({self.username!r}, {self.games!r})'