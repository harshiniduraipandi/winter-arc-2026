name = "Harshini"
tamil = 85
english = 78
maths = 92
science = 88
social = 80

total = tamil + english + maths + science + social
average = total / 5

print("Name:", name)
print("Total:", total)
print("Average:", average)
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)
print("Tamil:", tamil)
print("English:", english)
print("Maths:", maths)
print("Science:", science)
print("Social:", social)

if average >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")