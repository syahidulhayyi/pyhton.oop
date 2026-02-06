class Hero:
    def __init__(self, name, job, hp):
        self.name = name
        self.job = job
        self.__hp = hp # private biar ga bisa diubah asal
        self.max_hp = hp
        print(f"✨ Hero {self.name} telah di summon!")

    def get_hp(self):
        return self.__hp

    def set_hp(self, amount):
        self.__hp += amount
        if self.__hp > self.max_hp: self.__hp = self.max_hp
        if self.__hp < 0: self.__hp = 0

    def is_alive(self):
        return self.__hp > 0

    def take_damage(self, damage):
        self.__hp -= damage
        print(f"💥 {self.name} kena {damage} damage!")
        if self.__hp <= 0:
            self.__hp = 0
            print(f"🚫 {self.name} mati!")
        else:
            print(f"❤️ Sisa HP: {self.__hp}")

    def attack(self, enemy, damage):
        if not self.is_alive(): return
        print(f"⚔️ {self.name} nyerang {enemy.name}!")
        enemy.take_damage(damage)

    def __str__(self):
        status = "🟢 HIDUP" if self.is_alive() else "💀 MATI"
        return f"[{self.job}] {self.name} | HP: {self.__hp} | {status}"