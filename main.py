from classes import Warlock, Warrior, Evoker

p1 = Warlock(level=1)
p2 = Warrior(level=5)
p3 = Evoker(level=3)

for p in (p1, p2, p3):
    print(p.CLASS_NAME, "Level", p.level, p.stats)

p1.level_up()
print("After level up:", p1.CLASS_NAME, p1.level, p1.stats)
