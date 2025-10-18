marks = int(input("Enter your marks: "))

if marks >= 90:
    print(f"Marks: {marks} → Grade: A")
elif marks >= 75:
    print(f"Marks: {marks} → Grade: B")
elif marks >= 60:
    print(f"Marks: {marks} → Grade: C")
elif marks >= 40:
    print(f"Marks: {marks} → Grade: D")
else:
    print(f"Marks: {marks} → Grade: Fail")
