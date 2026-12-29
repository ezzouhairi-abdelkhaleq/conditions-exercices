n1=int(input("entre le pr : "))
n2=int(input("entre le dex : "))

if (n1>0 and n2>0) or (n1<0 and n2<0):
    print(" Produit positif")
elif n1==0 or n2==0 :
    print(" Produit null")
elif n1<0 or n2<0 :
    print(" Produit negatif")
