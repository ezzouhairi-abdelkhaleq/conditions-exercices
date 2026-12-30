#import random
#number=[22,33,1,4,2,6,7,8,100]

#prix=random.choice(number)
#heure=random.choice(number)
heure=int(input("entre l'heure : "))
prix=int(input("entre le prix"))
total=0
if heure > 24 or heure < 0  :
    print(f"arret de travail")
    
elif heure >= 20 and heure <= 6 :
    print(prix*1.5)
else :
    print(prix)

    

