#scholorship student marks py java math stat add is mpore than 350 and age should be less 18
py=int(input("Enter marks : "))
java=int(input("Enter marks : "))
math=int(input("Enter marks : "))
stat=int(input("Enter marks : "))
Age=int(input("Enter age of student : "))
total=py+java+math+stat
print("Total marks obtained by student : ", total)
if Age<18 and total>=350:
    print("Student is eligible for scholorship")
else:
    print("Not eligible")
