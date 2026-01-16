#Activity 1

def printnumber(n):
    iteration=0
    print("The number entered by the user is:", n)
    iteration+=1
    print("The number of iteration is:", iteration)
    
    printnumber(10)
    printnumber(20)
    
#Activity 2

def OnTime(n):
    iteration=0
    for i in range(1, n+1):
        iteration+=1
        print("The number of iteration is:", iteration)
        
OnTime(4)
OnTime(20)
OnTime(42)

#Activity 3

def ONSquareTime(n):
    iteration = 0
    for i in range(0, n):
        for j in range(0, n):
            print("*", end="")
            iteration+=1
        print("")
    print("The number of iteration  is:", iteration)
ONSquareTime(2)