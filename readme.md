# 🎓 Student Result Calculator (Python)

A command-line program that takes student names and marks, then instantly shows each student's **grade and GPA**, along with a class summary: average, highest, lowest, pass/fail counts, and the number of A+ students. All messages are in **Bangla**.

> Week 02, Mission 3 of my Python course. Practices `for` loops, `while` input validation, `if / elif` chains, and f-string formatting.

---

## ✨ Features

- 📥 Takes any number of students (name + marks)
- 🛡️ **Input validation**: marks outside 0–100 are rejected and asked again
- 🏅 Calculates **grade and GPA** for every student
- 📊 Class summary at the end:
  - Average marks (2 decimal places)
  - Highest marks and who got them
  - Lowest marks and who got them
  - Number of students who passed and failed
  - Number of A+ students
- 🚫 Handles **0 students** without crashing

---

## 📋 Grading Rules

|  Marks   | Grade | GPA  |
| :------: | :---: | :--: |
| 80 – 100 |  A+   | 5.00 |
| 70 – 79  |   A   | 4.00 |
| 60 – 69  |  A-   | 3.50 |
| 50 – 59  |   B   | 3.00 |
| 40 – 49  |   C   | 2.00 |
| 33 – 39  |   D   | 1.00 |
|  0 – 32  |   F   | 0.00 |

A student **passes** with any grade except F (marks 33 or above).

---

## 🚀 How to Run

**Requirements:** Python 3.6 or higher.

```bash
# 1. Clone the repository
git clone https://github.com/redwanhasan07208212/week02-mission3_result.py.git
cd week02-mission3_result.py

# 2. Run the program
python3 students_result.py
```

---

## 🧠 How It Works

### Program flow

```
Ask number of students
        │
        ├── 0 or less ──► "কোনো শিক্ষার্থী নেই" and exit
        │
        ▼
For each student:
   1. Read name and marks
   2. Marks outside 0–100? ──► ask again (while loop)
   3. Find grade and GPA (if / elif chain)
   4. Print name, marks, grade, GPA
   5. Update highest, lowest, total, pass count, A+ count
        │
        ▼
Print the class summary
```

### Why start with `highest = -1` and `lowest = 101`?

The starting values must be impossible marks, so that the **first student always replaces them**:

| Variable        | Start value | Reason                                                     |
| --------------- | ----------- | ---------------------------------------------------------- |
| `highest_marks` | `-1`        | Valid marks are never below 0, so any real mark beats it   |
| `lowest_marks`  | `101`       | Valid marks are never above 100, so any real mark beats it |

Starting `lowest_marks` at `100` would be a bug: if the only student scored 100, then `100 < 100` is false and the name would stay empty.

### Why check for 0 students?

The average is `sum_marks / number_of_students`. With 0 students that is a division by zero. The program checks first and prints a friendly message instead of crashing.

---

## 🧪 Test Cases

### Main test

**Input:** 4 students: রহিম 85, করিম 32, সুমি 67, জয়া 100

| Check           | Expected      |
| --------------- | ------------- |
| Grades          | A+, F, A-, A+ |
| Average         | 71.00         |
| Highest         | জয়া (100)    |
| Lowest          | করিম (32)     |
| Passed / Failed | 3 / 1         |
| A+ students     | 2             |

### Boundary marks

| Marks | Expected grade |
| :---: | :------------: |
|  80   |       A+       |
|  79   |       A        |
|  33   |       D        |
|  32   |       F        |

### Edge cases

| Input                   | Expected                                          |
| ----------------------- | ------------------------------------------------- |
| Number of students: `0` | "কোনো শিক্ষার্থী নেই", no crash                   |
| Marks: `105` or `-5`    | Asked again until the marks are between 0 and 100 |

---

## 🖥️ Sample Run

```
ছাত্রছাত্রীদের সংখ্যা লিখুন: 4
1 নাম লিখুন: রহিম
1 মার্কস লিখুন: 85
রহিম এর মার্কস: 85, গ্রেড: A+, GPA: 5.00
2 নাম লিখুন: করিম
2 মার্কস লিখুন: 32
করিম এর মার্কস: 32, গ্রেড: F, GPA: 0.00
3 নাম লিখুন: সুমি
3 মার্কস লিখুন: 67
সুমি এর মার্কস: 67, গ্রেড: A-, GPA: 3.50
4 নাম লিখুন: জয়া
4 মার্কস লিখুন: 100
জয়া এর মার্কস: 100, গ্রেড: A+, GPA: 5.00
গড় মার্কস: 71.00
সবচেয়ে বেশি মার্কস: 100 (জয়া)
সবচেয়ে কম মার্কস: 32 (করিম)
3 জন পাস করেছে।
1 জন ফেল করেছে।
2 জন A+ পেয়েছে।
```

---

## 📚 Concepts Practiced

- `for` loops with `range()`
- `while` loops for input validation
- `if / elif / else` chains (order matters)
- Tuple unpacking: `grade, gpa = "A+", 5.00`
- Tracking running values (sum, highest, lowest, counts)
- Guarding against division by zero
- f-strings with number formatting (`:.2f`)

---

## 🔮 Possible Improvements

- Print results in an aligned table using f-string padding (for example `{name:<10}`)
- Handle non-numeric input with `try / except ValueError`
- Save results to a CSV file
- Add a class-wide average GPA

---

## 👤 Author

**Redwan Hasan**
Frontend developer based in Dhaka, Bangladesh
[GitHub](https://github.com/redwanhasan07208212)
