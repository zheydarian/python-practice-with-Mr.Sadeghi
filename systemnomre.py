numbers = []
sum_ = 0
max_ = 0
count = 0
for i in range(99999) :
    num = int(input("enter 1 add, 2 remove, 3 result, 0 exit : "))
    if num == 1 :
        add = float(input("enter number : "))
        numbers.append(add)
        sum_ += add
        for i in numbers :
            if i > 15 :
                count += 1
        print("added")
        print("up 15 :" , count)
        print(numbers)
        
    elif num == 2 :
        dell = float(input("enter number : "))
        if dell in numbers :
            numbers.remove(dell)
            sum_ -= dell
            print("removed")
            
        else :
            print("out of range!")

    elif num == 3 :
        avg = sum_ / len(numbers)
        for i in numbers :
            if i > max_ :
                max_ = i
        print("avg :", avg)
        print("max :", max_)

    elif num == 0 :
        print("end")
        break
        