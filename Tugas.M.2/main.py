from warrior import Warrior
from mage import Mage
from healer import Healer
from monster import Monster

# summon hero & boss
aldos = Warrior("Aldos", 150)
nana = Mage("Nana", 100)
estes = Healer("Estes", 120)
boss = Monster("Raja Iblis", 300, is_boss=True)

print("\n=== ⚔️ GELUD PUN MUALAI... ===\n")

aldos.attack(boss, 30)
nana.ultimate(boss) # damage 100
boss.attack(nana)
estes.ultimate(nana) # heal nana
aldos.ultimate(boss) # damage 50, boss bakal rage abis ini
boss.attack(aldos) # damage lebih sakit karena rage

print("\n=== 📊 PADA AKHIRNYAA... ===")
print(aldos)
print(nana)
print(estes)
print(boss)