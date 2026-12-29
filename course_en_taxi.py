#import random
#number=[22,33,1,4,2,6,7,8,100]

#prix=random.choice(number)
#heure=random.choice(number)
heure=int(input("entre l'heure : "))
prix=int(input("entre le prix"))
total=0
if heure > 6 and heure<24 :
    total=prix*1.5
    print(total)
elif heure<6 and heure >0 :
    total=prix
    print(total)
else:
    print(f"arrete de travail")

