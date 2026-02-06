from hero import Hero

class Mage(Hero):
    def __init__(self, name, hp):
        super().__init__(name, "Mage", hp)

    def ultimate(self, enemy):
        if self.is_alive():
            print(f"🌟 {self.name} merapal METEOR FALL!")
            damage = 100
            enemy.take_damage(damage)