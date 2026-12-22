class Pacgums:
    """Gestion des pacgums du labyrinthe."""

    def __init__(self) -> None:
        """Initialisation des pacgums."""
        self.normal: set[tuple[int, int]] = set()
        self.super_pacgums: set[tuple[int, int]] = set()

    def populate(
        self,
        width: int,
        height: int,
        spawn: tuple[int, int]
    ) -> None:
        """Placement des pacgums dans le labyrinthe."""
        self.super_pacgums = {
            (0, 0),
            (width - 1, 0),
            (0, height - 1),
            (width - 1, height - 1)
        }
        self.normal.clear()
        for y in range(height):
            for x in range(width):
                position = (x, y)
                if position != spawn and position not in self.super_pacgums:
                    self.normal.add(position)

    def eat(self, position: tuple[int, int]) -> str | None:
        """Consommation d'une pacgum à la position donnée."""
        if position in self.normal:
            self.normal.remove(position)
            return "normal"
        elif position in self.super_pacgums:
            self.super_pacgums.remove(position)
            return "super"
        return None

    def is_empty(self) -> bool:
        """Vérification de l'absence de pacgums."""
        return len(self.normal) == 0 and len(self.super_pacgums) == 0


if __name__ == "__main__":
    pacgums = Pacgums()

    # Test 1 : ensembles initialement vides
    print(pacgums.is_empty())  # Attendu : True

    pacgums.populate(3, 3, (1, 1))

    # Test 2 : niveau rempli
    print(pacgums.is_empty())  # Attendu : False

    # Test 3 : manger une pacgum normale
    print(pacgums.eat((1, 0)))  # Attendu : normal
    print(len(pacgums.normal))  # Attendu : 3

    # Test 4 : manger deux fois la meme pacgum
    print(pacgums.eat((1, 0)))  # Attendu : None

    # Test 5 : manger une super pacgum
    print(pacgums.eat((0, 0)))  # Attendu : super
    print(len(pacgums.super_pacgums))  # Attendu : 3

    # Test 6 : cellule vide
    print(pacgums.eat((1, 1)))  # Attendu : None

    # Test 7 : position hors du labyrinthe
    print(pacgums.eat((99, 99)))  # Attendu : None

    # Test 8 : manger toutes les pacgums normales
    for position in list(pacgums.normal):
        pacgums.eat(position)

    print(len(pacgums.normal))  # Attendu : 0
    print(pacgums.is_empty())  # Attendu : False

    # Test 9 : manger toutes les super pacgums
    for position in list(pacgums.super_pacgums):
        pacgums.eat(position)

    print(len(pacgums.super_pacgums))  # Attendu : 0
    print(pacgums.is_empty())  # Attendu : True
