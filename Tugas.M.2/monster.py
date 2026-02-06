class Monster:
    def __init__(self, name, hp, is_boss=False):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.is_boss = is_boss
        self.is_rage = False
        print(f"☣︎ Monster {self.name} muncul!")

    def take_damage(self, damage):
        self.hp -= damage
        print(f"💥 {self.name} kena {damage} damage")
        
        # boss bakal marah kalau HP sisa setengah
        if self.is_boss and self.hp <= (self.max_hp / 2) and not self.is_rage:
            print("\n😈 BOSS RAGE MODE: DAMAGE NAIK!")
            self.is_rage = True
            
        if self.hp <= 0:
            self.hp = 0
            print(f"🚫 {self.name} kalah!")

    def attack(self, target):
        damage = 40 if self.is_rage else 20
        print(f"👹 {self.name} nyerang {target.name}!")
        target.take_damage(damage)

    def __str__(self):
        status = "💚 HIDUP" if self.hp > 0 else "💀 MATI"
        return f"[{self.name} | HP:{self.hp} | {status}]"