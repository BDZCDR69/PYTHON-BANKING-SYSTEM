n = int(input().strip())

if n%2==1:
        print("Werid")

if n%2==0:
    if 2<= n <=5:
        print("Not Weird")
    else:    
        if 6<= n <=20:
            print("Weird")
        else:
            if n%2==0 and n<20:
                print("Not Weird")    