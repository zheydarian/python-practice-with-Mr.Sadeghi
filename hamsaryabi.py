# برنامه همسریابی
# member1
age1 = int(input("enter age : "))
minage1 = int(input("enter min favorit age : "))
maxage1 = int(input("enter max favorit age : "))
city1 = input("enter your city : ")
fdis1 = int(input("enter max distance : "))
id1 = bool(int(input("enter your identity code 0 or 1 : ")))
ms1 = bool(int(input("enter your membership code 0 or 1 : ")))
pics1 = int(input("enter your pictures count : "))
b1 = input("enter your blocked id : ")
dis1 = int(input("enter your distance : "))

# member2
age2 = int(input("enter age : "))
minage2 = int(input("enter min favorit age : "))
maxage2 = int(input("enter max favorit age : "))
city2 = input("enter your city : ")
fdis2 = int(input("enter max distance : "))
id2 = bool(int(input("enter your identity code 0 or 1 : ")))
ms2 = bool(int(input("enter your membership code 0 or 1 : ")))
pics2 = int(input("enter your pictures count : "))
b2 = input("enter your blocked id : ")
dis2 = int(input("enter your distance : "))


if age1 >= 18 and id1 and pics1 >= 2 and age2 >= minage1 and age2 <= maxage1 and not(b1) :
    if age2 >= 18 and id2 and pics2 >= 2 and age1 >= minage2 and age1 <= maxage2 and not(b2) :
        if city1 == city2 or dis2 == fdis1 or dis1 == fdis2:
            print("congratulations to your both, enjoy toghether")
else :
    print("try again later")



