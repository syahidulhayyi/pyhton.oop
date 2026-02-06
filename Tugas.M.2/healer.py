from hero import Hero

class Healer(Hero):
    def __init__(self, name, hp):
        super().__init__(name, "Healer", hp)

    def ultimate(self, target):
        if self.is_alive():
            print(f"💖 {self.name} menggunakan GREAT HEAL ke {target.name}!")
            target.set_hp(50)