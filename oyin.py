import random

son = random.randint(1, 100)
<<<<<<< HEAD
print("Xush kelibsiz! Men 1 dan 100 gacha son o'yladim.")
=======
print("Assalomu alaykum! Men 1 dan 100 gacha son o'yladim.")
>>>>>>> salomlashish

while True:
    javob = input("Sonni toping: ")
    if not javob.isdigit():
        print("Faqat son kiriting.")
        continue
    taxmin = int(javob)
    if taxmin < son:
        print("Kattaroq son ayting.")
    elif taxmin > son:
        print("Kichikroq son ayting.")
    else:
        print("To'g'ri topdingiz!")
        print(random.choice(["Barakalla!", "Ajoyib!", "Zo'r!", "Qoyil!", "A'lo!"]))
        break
