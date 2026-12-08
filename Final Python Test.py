
# Q1 Reverse number without string conversion
def q1():
    n = int(input("Number: "))
    t, rev = abs(n), 0
    while t > 0:
        rev = rev * 10 + t % 10
        t //= 10
    print("Reverse:", -rev if n < 0 else rev)

# Q2 Number palindrome
def q2():
    n = int(input("Number: "))
    t, rev = n, 0
    while t > 0:
        rev = rev * 10 + t % 10
        t //= 10
    print("Palindrome" if n >= 0 and n == rev else "Not palindrome")

# Q3 Armstrong number
def q3():
    n = int(input("Number: "))
    t, total = abs(n), 0
    power = len(str(t))
    while t > 0:
        digit = t % 10
        total += digit ** power
        t //= 10
    print("Armstrong" if n >= 0 and total == n else "Not Armstrong")

# Q4 Factorial using loop
def q4():
    n = int(input("Number: "))
    if n < 0:
        print("Not defined for negative numbers")
    else:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        print("Factorial:", fact)

# Q5 Fibonacci series up to N terms
def q5():
    n = int(input("Number of terms: "))
    a, b = 0, 1
    for i in range(max(0, n)):
        print(a, end=" ")
        a, b = b, a + b
    print()

# Q6 Prime number check
def q6():
    n = int(input("Number: "))
    prime = n > 1
    for i in range(2, n):
        if n % i == 0:
            prime = False
            break
    print("Prime" if prime else "Not prime")

# Q7 Prime numbers from 1 to 100
def q7():
    for n in range(2, 101):
        prime = True
        for i in range(2, n):
            if n % i == 0:
                prime = False
                break
        if prime:
            print(n, end=" ")
    print()

# Q8 GCD and LCM
def q8():
    a = int(input("First number: "))
    b = int(input("Second number: "))
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = 0 if gcd == 0 else abs(a * b) // gcd
    print("GCD:", gcd, "LCM:", lcm)

# Q9 Reverse string without slicing
def q9():
    s = input("String: ")
    rev = ""
    for ch in s:
        rev = ch + rev
    print("Reverse:", rev)

# Q10 String palindrome
def q10():
    s = input("String: ")
    rev = ""
    for ch in s:
        rev = ch + rev
    print("Palindrome" if s == rev else "Not palindrome")

# Q11 Count vowels, consonants, digits and special characters
def q11():
    s = input("String: ")
    v = c = d = special = 0
    for ch in s:
        if ch.isalpha():
            if ch.lower() in "aeiou":
                v += 1
            else:
                c += 1
        elif ch.isdigit():
            d += 1
        elif not ch.isspace():
            special += 1
    print("Vowels:", v, "Consonants:", c, "Digits:", d, "Special:", special)

# Q12 Frequency of each character
def q12():
    s = input("String: ")
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    for ch in freq:
        print(repr(ch), ":", freq[ch])

# Q13 First non-repeating character
def q13():
    s = input("String: ")
    for ch in s:
        count = 0
        for x in s:
            if x == ch:
                count += 1
        if count == 1:
            print("First non-repeating:", ch)
            break
    else:
        print("No non-repeating character")

# Q14 Remove duplicate characters
def q14():
    s = input("String: ")
    result = ""
    for ch in s:
        if ch not in result:
            result += ch
    print(result)

# Q15 Check anagrams
def q15():
    a = input("First string: ").replace(" ", "").lower()
    b = input("Second string: ").replace(" ", "").lower()
    print("Anagrams" if sorted(a) == sorted(b) else "Not anagrams")

# Q16 Longest word in a sentence
def q16():
    words = input("Sentence: ").split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    print("Longest word:", longest if longest else "No word")

# Q17 Second-largest distinct element without sort()
def q17():
    a = list(map(int, input("List values: ").split()))
    largest = second = None
    for n in a:
        if largest is None or n > largest:
            second, largest = largest, n
        elif n != largest and (second is None or n > second):
            second = n
    print("Second largest:", second if second is not None else "Not available")

# Q18 Remove duplicates from list without set()
def q18():
    a = list(map(int, input("List values: ").split()))
    result = []
    for n in a:
        if n not in result:
            result.append(n)
    print(result)

# Q19 Common elements between two lists
def q19():
    a = list(map(int, input("First list: ").split()))
    b = list(map(int, input("Second list: ").split()))
    common = []
    for n in a:
        if n in b and n not in common:
            common.append(n)
    print("Common:", common)

# Q20 Move zeros to end, preserving other order
def q20():
    a = list(map(int, input("List values: ").split()))
    result = []
    zeros = 0
    for n in a:
        if n == 0:
            zeros += 1
        else:
            result.append(n)
    for i in range(zeros):
        result.append(0)
    print(result)

# Q21 Missing number from 1 to N (exactly one missing number)
def q21():
    n = int(input("N: "))
    a = list(map(int, input("Enter available numbers: ").split()))
    print("Missing number:", n * (n + 1) // 2 - sum(a))

# Q22 Maximum difference, larger value must occur later
def q22():
    a = list(map(int, input("List values: ").split()))
    if len(a) < 2:
        print("Enter at least two values")
        return
    smallest = a[0]
    best = a[1] - a[0]
    for i in range(1, len(a)):
        best = max(best, a[i] - smallest)
        smallest = min(smallest, a[i])
    print("Maximum difference:", best)

# Q23 Rotate list right by K positions
def q23():
    a = list(map(int, input("List values: ").split()))
    k = int(input("K: "))
    if len(a) == 0:
        print([])
    else:
        k %= len(a)
        print(a[-k:] + a[:-k] if k else a)

# Q24 All pairs with given sum
def q24():
    a = list(map(int, input("List values: ").split()))
    target = int(input("Target: "))
    found = False
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] + a[j] == target:
                print(a[i], a[j])
                found = True
    if not found:
        print("No pairs found")

# Q25 Word frequency in a paragraph
def q25():
    s = input("Paragraph: ").lower()
    freq = {}
    for word in s.split():
        word = word.strip(".,!?;:\"'()[]{}")
        if word:
            freq[word] = freq.get(word, 0) + 1
    print(freq)

# Q26 Merge dictionaries and add common-key values
def q26():
    a = {"a": 10, "b": 20, "c": 30}
    b = {"b": 5, "c": 15, "d": 40}
    result = a.copy()
    for key in b:
        if key in result:
            result[key] += b[key]
        else:
            result[key] = b[key]
    print(result)

# Q27 Sort dictionary by values (ascending), using loops
def q27():
    data = {"Amit": 75, "Neha": 90, "Ravi": 65, "Priya": 85}
    items = list(data.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][1] > items[j][1]:
                items[i], items[j] = items[j], items[i]
    print(dict(items))

# Q28 Student with highest marks
def q28():
    students = [
        {"name": "Amit", "marks": 78},
        {"name": "Neha", "marks": 92},
        {"name": "Ravi", "marks": 85}
    ]
    highest = students[0]
    for student in students:
        if student["marks"] > highest["marks"]:
            highest = student
    print("Highest scorer:", highest)

# Q29 Group words by first character
def q29():
    words = ["apple", "ant", "ball", "bat", "cat", "car"]
    groups = {}
    for word in words:
        first = word[0]
        if first not in groups:
            groups[first] = []
        groups[first].append(word)
    print(groups)

# Q30 Convert two lists into a dictionary
def q30():
    keys = ["name", "age", "city"]
    values = ["Amit", 20, "Nashik"]
    result = {}
    for i in range(len(keys)):
        result[keys[i]] = values[i]
    print(result)

# Q31 Recursive factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def q31():
    n = int(input("Number: "))
    if n < 0:
        print("Not defined for negative numbers")
    else:
        print("Factorial:", factorial(n))

# Q32 Recursive sum of digits
def sum_digits(n):
    n = abs(n)
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

def q32():
    n = int(input("Number: "))
    print("Sum of digits:", sum_digits(n))

# Q33 Own map() function (without built-in map)
def my_map(function, values):
    result = []
    for value in values:
        result.append(function(value))
    return result

def q33():
    numbers = [1, 2, 3, 4, 5]
    print("Original:", numbers)
    print("Doubled:", my_map(lambda x: x * 2, numbers))

# Q34 Function returning only even numbers
def q34():
    a = list(map(int, input("List values: ").split()))
    even = []
    for n in a:
        if n % 2 == 0:
            even.append(n)
    print("Even numbers:", even)

# Q35 Flatten a nested list using recursion
def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result += flatten(item)
        else:
            result.append(item)
    return result

def q35():
    data = [1, [2, 3], [4, [5, 6]], 7]
    print("Nested list:", data)
    print("Flattened list:", flatten(data))

# Q36 Student Management System
def q36():
    students = {}
    while True:
        print("\\n1.Add  2.Display  3.Search by ID  4.Update  5.Delete  6.Back")
        ch = input("Choice: ")
        if ch == "1":
            sid = input("Student ID: ")
            if sid in students:
                print("ID already exists")
            else:
                students[sid] = {"name": input("Name: "), "age": input("Age: ")}
                print("Student added")
        elif ch == "2":
            if not students:
                print("No records")
            for sid, info in students.items():
                print(sid, info)
        elif ch == "3":
            sid = input("Student ID: ")
            print(students.get(sid, "Student not found"))
        elif ch == "4":
            sid = input("Student ID: ")
            if sid in students:
                students[sid]["name"] = input("New name: ")
                students[sid]["age"] = input("New age: ")
                print("Updated")
            else:
                print("Student not found")
        elif ch == "5":
            sid = input("Student ID: ")
            if sid in students:
                del students[sid]
                print("Deleted")
            else:
                print("Student not found")
        elif ch == "6":
            break
        else:
            print("Invalid choice")

# Q37 Bank Account Management
def q37():
    account = None
    while True:
        print("\\n1.Create account  2.Deposit  3.Withdraw  4.Balance  5.Details  6.Back")
        ch = input("Choice: ")
        if ch == "1":
            if account is not None:
                print("Account already created")
            else:
                account = {"name": input("Name: "),
                           "id": input("Account number: "), "balance": 0.0}
                print("Account created")
        elif ch in ["2", "3", "4", "5"]:
            if account is None:
                print("Create account first")
            elif ch == "2":
                amount = float(input("Deposit amount: "))
                if amount > 0:
                    account["balance"] += amount
                    print("Deposited")
                else:
                    print("Enter a positive amount")
            elif ch == "3":
                amount = float(input("Withdraw amount: "))
                if amount <= 0:
                    print("Enter a positive amount")
                elif amount <= account["balance"]:
                    account["balance"] -= amount
                    print("Withdrawn")
                else:
                    print("Insufficient balance")
            elif ch == "4":
                print("Balance:", account["balance"])
            elif ch == "5":
                print(account)
        elif ch == "6":
            break
        else:
            print("Invalid choice")

# Q38 Employee Salary Management
def q38():
    employees = []
    while True:
        print("\\n1.Add employee  2.Display salary details  3.Back")
        ch = input("Choice: ")
        if ch == "1":
            emp_id = input("Employee ID: ")
            name = input("Name: ")
            basic = float(input("Basic salary: "))
            allowance = float(input("Allowance: "))
            rate = float(input("Deduction percentage: "))
            gross = basic + allowance
            deduction = gross * rate / 100
            net = gross - deduction
            employees.append({"id": emp_id, "name": name, "gross": gross,
                              "deduction": deduction, "net": net})
            print("Employee added")
        elif ch == "2":
            if not employees:
                print("No employee records")
            for emp in employees:
                print(emp)
        elif ch == "3":
            break
        else:
            print("Invalid choice")

# Q39 Library Management System
def q39():
    books = {}
    while True:
        print("\\n1.Add book  2.Display available  3.Issue  4.Return  5.Search title  6.Back")
        ch = input("Choice: ")
        if ch == "1":
            bid = input("Book ID: ")
            if bid in books:
                print("Book ID already exists")
            else:
                books[bid] = {"title": input("Title: "),
                              "author": input("Author: "), "available": True}
                print("Book added")
        elif ch == "2":
            found = False
            for bid, book in books.items():
                if book["available"]:
                    print(bid, book)
                    found = True
            if not found:
                print("No available books")
        elif ch == "3":
            bid = input("Book ID to issue: ")
            if bid not in books:
                print("Book not found")
            elif not books[bid]["available"]:
                print("Already issued")
            else:
                books[bid]["available"] = False
                print("Book issued")
        elif ch == "4":
            bid = input("Book ID to return: ")
            if bid not in books:
                print("Book not found")
            elif books[bid]["available"]:
                print("Book was not issued")
            else:
                books[bid]["available"] = True
                print("Book returned")
        elif ch == "5":
            title = input("Title to search: ").lower()
            found = False
            for bid, book in books.items():
                if title in book["title"].lower():
                    print(bid, book)
                    found = True
            if not found:
                print("Book not found")
        elif ch == "6":
            break
        else:
            print("Invalid choice")

# Q40 Task Management Application
def q40():
    tasks = {}
    while True:
        print("\\n1.Add  2.View  3.Update  4.Delete  5.Complete  6.Completed  7.Pending  8.Back")
        ch = input("Choice: ")
        if ch == "1":
            tid = input("Task ID: ")
            if tid in tasks:
                print("Task ID already exists")
            else:
                tasks[tid] = {"title": input("Task title: "), "completed": False}
                print("Task added")
        elif ch == "2":
            if not tasks:
                print("No tasks")
            for tid, task in tasks.items():
                status = "Completed" if task["completed"] else "Pending"
                print(tid, task["title"], "-", status)
        elif ch == "3":
            tid = input("Task ID: ")
            if tid in tasks:
                tasks[tid]["title"] = input("New task title: ")
                print("Task updated")
            else:
                print("Task not found")
        elif ch == "4":
            tid = input("Task ID: ")
            if tid in tasks:
                del tasks[tid]
                print("Task deleted")
            else:
                print("Task not found")
        elif ch == "5":
            tid = input("Task ID: ")
            if tid in tasks:
                tasks[tid]["completed"] = True
                print("Marked completed")
            else:
                print("Task not found")
        elif ch in ["6", "7"]:
            wanted = (ch == "6")
            found = False
            for tid, task in tasks.items():
                if task["completed"] == wanted:
                    print(tid, task["title"])
                    found = True
            if not found:
                print("No matching tasks")
        elif ch == "8":
            break
        else:
            print("Invalid choice")

# Main menu: run one question at a time.
programs = {
    1:q1, 2:q2, 3:q3, 4:q4, 5:q5, 6:q6, 7:q7, 8:q8,
    9:q9, 10:q10, 11:q11, 12:q12, 13:q13, 14:q14, 15:q15, 16:q16,
    17:q17, 18:q18, 19:q19, 20:q20, 21:q21, 22:q22, 23:q23, 24:q24,
    25:q25, 26:q26, 27:q27, 28:q28, 29:q29, 30:q30, 31:q31, 32:q32,
    33:q33, 34:q34, 35:q35, 36:q36, 37:q37, 38:q38, 39:q39, 40:q40
}

while True:
    print("\\n========== PYTHON PRACTICAL ==========")
    print("Select question number 1 to 40, or 0 to exit.")
    try:
        choice = int(input("Question number: "))
    except ValueError:
        print("Please enter a number")
        continue
    if choice == 0:
        print("Program ended")
        break
    elif choice in programs:
        print("\\nRunning Q", choice)
        programs[choice]()
    else:
        print("Invalid question number")
