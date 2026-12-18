m1 = int(input("Enter marks of Subject 1: "))
m2 = int(input("Enter marks of Subject 2: "))
m3 = int(input("Enter marks of Subject 3: "))
m4 = int(input("Enter marks of Subject 4: "))
m5 = int(input("Enter marks of Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
avg = total / 5

if avg >= 90:
    grade = "A+"
elif avg >= 75:
    grade = "A"
elif avg >= 60:
    grade = "B"
elif avg >= 40:
    grade = "C"
else:
    grade = "Fail"

print("Total Marks =", total)
print("Average =", avg)
print("Grade =", grade)
