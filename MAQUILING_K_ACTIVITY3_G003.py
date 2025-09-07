test1 = int(input("Enter test 1 score (0-25): "))
test2 = int(input("Enter test 2 score (0-25): "))
exam = int(input("Enter main exam score (0-50): "))

if 0 <= test1 <= 25 and 0 <= test2 <= 25 and 0 <= exam <= 50:
    total = test1 + test2 + exam

    if total < 50 or exam < 25:
        remarks=("Fail")
    elif total > 80:
        remarks=("Distinction")
    elif 60 <= total <= 80:
        remarks=("Credit")
    elif 50 <= total <= 59:
        remarks=("Pass")

    print("Total score:",total)
    print("Your grade is:",remarks)

else:
    print("Invalid input. You must input scores between 0 and 25, and exam score between 0 and 50.")

