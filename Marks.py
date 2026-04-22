print("Enter the marks for five subjects")
marksOne=int(input("enter marks of subject one"))
marksTwo=int(input("enter marks of subject two"))
marksThree=int(input("enter marks of subject three"))
marksFour=int(input("enter marks of subject four"))
marksFive=int(input("enter marks of subject five"))
add=marksOne+marksTwo+marksThree+marksFour+marksFive
average=add/5
if average>=91 and average<=100:
    print("you got A1")
elif average>=81 and average<=91:
    print("you got A2")
elif average>=71 and average<=81:
    print("you got A3")
elif average>=61 and average<=71:
    print("you got A4")
elif average>=51 and average<=61:
    print("you got A5")
elif average>=0 and average<=51:
    print("you got A6")
else:
    print("invalid input")
