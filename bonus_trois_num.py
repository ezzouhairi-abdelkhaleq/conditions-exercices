a=int(input("entrer le pr : "))
b=int(input("entrer le dx : "))
c=int(input("entrer le tr : "))
if a==0 or b==0 or c==0 :
    print("null")
coutern=0
if a<0 :
    coutern+=1
if  b<0:
    coutern+=1
if c<0:
    coutern+=1

if coutern==2 or coutern==0:
    print('positif')
else:
    print('negatif')
