#1-5km perkm 5 6-12km perkm 6 13 to 20 perkm 8 21-30 10rs
km=float(input("Enter no of kms : "))
if km>1 and km<=5:
    print("Price is : ",km*5)
elif km>=6 and km<=12:
    print("Price is : ",(km-5)*6+25)
elif km>=13 and km<=20:
    print("Price is : ",(km-12)*8+25+42)
elif km>=21 and km<=30:
    print("Price is : ",(km-20)*10+25+42+64)
elif km>30:
    print("Ride not possible")
else:
    print("Please cancel the ride")
