#marks >50 average >60 good >90 excellent
marks=float(input("Enter marks"))
if marks>50 and marks<=60:
    print("Average")
elif marks>60 and marks<=90:
    print("Good")
elif marks>90:
    print("Excellent")
elif marks<=50:
    print("Below Average")
