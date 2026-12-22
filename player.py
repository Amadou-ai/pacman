RIGHT = (1, 0)
LEFT = (-1, 0)
UP = (0, -1)
DOWN = (0, 1)

VALID_DIRECTIONS = (RIGHT, LEFT, UP, DOWN)

DIRECTION_TO_WALL = {
    UP: 1,
    RIGHT: 2,
    DOWN: 4,
    LEFT: 8,
}


class Player:
    def __init__(
        self,
        x: int,
        y: int,
        direction: tuple[int, int] = RIGHT
    ) -> None:
        """Initialisation des attributs de pacman."""
        self.x = x
        self.y = y
        self.direction = RIGHT
        self.change_direction(direction)
        self.spawn_x = x
        self.spawn_y = y
        self.lives = 3

    def move(self, width: int, height: int, maze: list[list[int]]) -> None:
        """Changement de position en fonction de la direction de pacman."""
        wall = DIRECTION_TO_WALL[self.direction]
        cell = maze[self.y][self.x]
        dx, dy = self.direction
        new_x = self.x + dx
        new_y = self.y + dy
        if (
            0 <= new_x < width
            and 0 <= new_y < height
            and (cell & wall) == 0
        ):
            self.x = new_x
            self.y = new_y

    def change_direction(self, direction: tuple[int, int]) -> None:
        """Changement de direction de pacman."""
        if direction in VALID_DIRECTIONS:
            self.direction = direction

    def respawn(self) -> None:
        """Réinitialisation de la position de pacman."""
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = RIGHT

    def lose_life(self) -> None:
        """Diminution du nombre de vies de pacman."""
        if self.lives > 0:
            self.lives -= 1
            if self.lives > 0:
                self.respawn()


if __name__ == "__main__":
    player = Player(2, 2)

    # Test 1 : initialisation
    print(player.lives)  # Attendu : 3
    print(player.spawn_x, player.spawn_y)  # Attendu : 2 2

    # Test 2 : réapparition sans perte de vie
    player.x = 4
    player.y = 1
    player.change_direction(UP)
    player.respawn()
    print(player.x, player.y)  # Attendu : 2 2
    print(player.direction)  # Attendu : (1, 0)
    print(player.lives)  # Attendu : 3

    # Test 3 : première perte de vie
    player.x = 4
    player.y = 1
    player.lose_life()
    print(player.lives)  # Attendu : 2
    print(player.x, player.y)  # Attendu : 2 2

    # Test 4 : deuxième perte de vie
    player.lose_life()
    print(player.lives)  # Attendu : 1

    # Test 5 : dernière vie, sans réapparition
    player.x = 3
    player.y = 1
    player.lose_life()
    print(player.lives)  # Attendu : 0
    print(player.x, player.y)  # Attendu : 3 1

    # Test 6 : empêcher les vies négatives
    player.lose_life()
    print(player.lives)  # Attendu : 0
