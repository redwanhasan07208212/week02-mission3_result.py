number_of_students = int(input("ছাত্রছাত্রীদের সংখ্যা লিখুন: "))

if number_of_students <= 0:
    print("কোনো শিক্ষার্থী নেই")
else:
    sum_marks = 0
    pass_count = 0
    count_A_plus = 0
    highest_marks = -1
    highest_marks_name = ""
    lowest_marks = 101
    lowest_marks_name = ""

    for i in range(number_of_students):
        name = input(f"{i+1} নাম লিখুন: ")
        marks = int(input(f"{i+1} মার্কস লিখুন: "))
        while marks < 0 or marks > 100:
            marks = int(input(f"{i+1} মার্কস লিখুন (0 থেকে 100 এর মধ্যে): "))

        if marks >= 80:
            grade, gpa = "A+", 5.00
        elif marks >= 70:
            grade, gpa = "A", 4.00
        elif marks >= 60:
            grade, gpa = "A-", 3.50
        elif marks >= 50:
            grade, gpa = "B", 3.00
        elif marks >= 40:
            grade, gpa = "C", 2.00
        elif marks >= 33:
            grade, gpa = "D", 1.00
        else:
            grade, gpa = "F", 0.00

        print(f"{name} এর মার্কস: {marks}, গ্রেড: {grade}, GPA: {gpa:.2f}")

        if marks > highest_marks:
            highest_marks = marks
            highest_marks_name = name
        if marks < lowest_marks:
            lowest_marks = marks
            lowest_marks_name = name

        if grade != "F":
            pass_count += 1
        if grade == "A+":
            count_A_plus += 1
        sum_marks += marks

    avg_marks = sum_marks / number_of_students

    print(f"গড় মার্কস: {avg_marks:.2f}")
    print(f"সবচেয়ে বেশি মার্কস: {highest_marks} ({highest_marks_name})")
    print(f"সবচেয়ে কম মার্কস: {lowest_marks} ({lowest_marks_name})")
    print(f"{pass_count} জন পাস করেছে।")
    print(f"{number_of_students - pass_count} জন ফেল করেছে।")
    print(f"{count_A_plus} জন A+ পেয়েছে।")