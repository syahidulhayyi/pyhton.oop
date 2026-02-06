from hero import Hero

class Warrior(Hero):
    def __init__(self, name, hp):
        super().__init__(name, "Warrior", hp)

    def ultimate(self, enemy):
        if self.is_alive():
            print(f"💪 {self.name} pake Power Strike!")
            enemy.take_damage(50)
            