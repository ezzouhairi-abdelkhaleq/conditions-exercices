volume=float(input("entre le volume en m3 :"))
if volume<=0:
    print("Erreur")
elif volume <=6 : #6->2
    prix=volume*2
    print(f"prix :{round(prix,2)} dh")
elif volume <=20 :#6 + 14
    prix=(6*2)+((volume - 6)*5)
    print(f"prix :{round(prix,2)} dh")
else :
    prix=(6*2)+(14*5)+((volume-20)*8)
    print(f"prix :{round(prix,2)} dh")