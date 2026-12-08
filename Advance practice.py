
# Q1. Find the data type of every value in a mixed list.
def q1():
    values = [10, 3.14, "Python", True, [1, 2], (3, 4), {"a": 1}]
    for value in values:
        print(value, ":", type(value))


# Q2. Convert a nested list into a tuple of tuples.
def q2():
    data = [[1, 2], [3, 4], [5, 6]]
    result = tuple(tuple(row) for row in data)
    print("Original list:", data)
    print("Tuple of tuples:", result)


# Q3. Remove duplicates from a mixed list, preserving order.
def q3():
    values = [10, "apple", 20, "apple", 10, 3.5, True, 3.5]
    result = []
    for value in values:
        if value not in result:
            result.append(value)
    print("Original list:", values)
    print("Without duplicates:", result)



# Q4. Check whether a number is a power of 2 using bitwise operators.
def q4():
    n = int(input("Enter a number: "))
    if n > 0 and (n & (n - 1)) == 0:
        print("Power of 2")
    else:
        print("Not a power of 2")


# Q5. Swap two numbers using bitwise XOR.
def q5():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Before swapping:", a, b)

    a = a ^ b
    b = a ^ b
    a = a ^ b

    print("After swapping:", a, b)


# Q6. Check divisibility by both 4 and 6 using logical operators.
def q6():
    n = int(input("Enter a number: "))
    if n % 4 == 0 and n % 6 == 0:
        print("Divisible by both 4 and 6")
    else:
        print("Not divisible by both 4 and 6")


# Q7. Calculate electricity bill using sample unit rates.
# Sample slabs: first 100 units = Rs. 1.50/unit,
# next 100 units = Rs. 2.50/unit, above 200 = Rs. 4/unit.
def q7():
    units = float(input("Enter electricity units: "))
    if units < 0:
        print("Units cannot be negative")
    elif units <= 100:
        bill = units * 1.50
        print("Electricity bill: Rs.", bill)
    elif units <= 200:
        bill = (100 * 1.50) + (units - 100) * 2.50
        print("Electricity bill: Rs.", bill)
    else:
        bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4
        print("Electricity bill: Rs.", bill)


# Q8. Check whether three sides can form a triangle.
def q8():
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))

    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        print("The sides can form a triangle")
    else:
        print("The sides cannot form a triangle")


# Q9. Determine triangle type.
def q9():
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))

    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        print("Invalid triangle")
    elif a == b and b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")


# Q10. Simple ATM menu: withdraw, deposit and balance.
def q10():
    balance = 1000.0
    while True:
        print("\\n1. Withdraw  2. Deposit  3. Balance  4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Enter a positive amount")
            elif amount <= balance:
                balance -= amount
                print("Withdrawal successful")
            else:
                print("Insufficient balance")
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                print("Deposit successful")
            else:
                print("Enter a positive amount")
        elif choice == "3":
            print("Available balance: Rs.", balance)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


# Q11. Calculate income tax using sample annual income slabs.
# Assumed slabs: up to Rs. 2,50,000 = 0%;
# next Rs. 2,50,000 = 5%; next Rs. 5,00,000 = 20%;
# income above Rs. 10,00,000 = 30%.
def q11():
    income = float(input("Enter annual income in Rs.: "))

    if income < 0:
        print("Income cannot be negative")
    elif income <= 250000:
        tax = 0
    elif income <= 500000:
        tax = (income - 250000) * 0.05
    elif income <= 1000000:
        tax = (250000 * 0.05) + (income - 500000) * 0.20
    else:
        tax = (250000 * 0.05) + (500000 * 0.20) + (income - 1000000) * 0.30

    if income >= 0:
        print("Calculated tax: Rs.", tax)


# Q12. Menu-driven calculator using if-elif.
def q12():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("1. Addition  2. Subtraction  3. Multiplication  4. Division")
    choice = input("Enter choice: ")

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Division by zero is not allowed")
    else:
        print("Invalid choice")



# Q13. Print all prime numbers between 1 and n.
def q13():
    n = int(input("Enter n: "))
    print("Prime numbers:")
    for number in range(2, n + 1):
        prime = True
        for i in range(2, number):
            if number % i == 0:
                prime = False
                break
        if prime:
            print(number, end=" ")
    print()


# Q14. Factorial using a loop.
def q14():
    n = int(input("Enter a number: "))
    if n < 0:
        print("Factorial is not defined for negative numbers")
    else:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        print("Factorial:", fact)


# Q15. Fibonacci series up to n terms.
def q15():
    n = int(input("Enter number of terms: "))
    a, b = 0, 1
    for i in range(max(0, n)):
        print(a, end=" ")
        a, b = b, a + b
    print()


# Q16. Check Armstrong number.
def q16():
    n = int(input("Enter a number: "))
    temp = abs(n)
    power = len(str(temp))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    if n >= 0 and total == n:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")


# Q17. Reverse a number and check palindrome.
def q17():
    n = int(input("Enter a number: "))
    temp = abs(n)
    reverse = 0

    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10

    if n < 0:
        reverse = -reverse

    print("Reverse:", reverse)
    if n >= 0 and n == reverse:
        print("Palindrome number")
    else:
        print("Not a palindrome number")


# Q18. Find GCD of two numbers using a loop.
def q18():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    x, y = abs(a), abs(b)

    while y != 0:
        remainder = x % y
        x = y
        y = remainder

    print("GCD:", x)



# Q19. Function to check whether a string is a palindrome.
def is_palindrome(text):
    reverse = ""
    for ch in text:
        reverse = ch + reverse
    return text == reverse

def q19():
    text = input("Enter a string: ")
    if is_palindrome(text):
        print("Palindrome string")
    else:
        print("Not a palindrome string")


# Q20. Function to count vowels and consonants.
def count_vowels_consonants(text):
    vowels = 0
    consonants = 0
    for ch in text:
        if ch.isalpha():
            if ch.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants

def q20():
    text = input("Enter a string: ")
    v, c = count_vowels_consonants(text)
    print("Vowels:", v)
    print("Consonants:", c)


# Q21. Function to calculate simple and compound interest.
def calculate_interest(principal, rate, time):
    simple = (principal * rate * time) / 100
    amount = principal * (1 + rate / 100) ** time
    compound = amount - principal
    return simple, compound

def q21():
    p = float(input("Enter principal amount: "))
    r = float(input("Enter annual rate (%): "))
    t = float(input("Enter time in years: "))

    if p < 0 or r < 0 or t < 0:
        print("Values cannot be negative")
    else:
        si, ci = calculate_interest(p, r, t)
        print("Simple interest:", si)
        print("Compound interest (compounded yearly):", ci)


# Q22. Function to return all factors of a number.
def find_factors(n):
    factors = []
    for i in range(1, abs(n) + 1):
        if n % i == 0:
            factors.append(i)
    return factors

def q22():
    n = int(input("Enter a non-zero number: "))
    if n == 0:
        print("Every non-zero integer divides 0; factors are not listed here")
    else:
        print("Factors:", find_factors(n))


# Q23. Function to find second-largest distinct number in a list.
def second_largest(numbers):
    largest = None
    second = None
    for n in numbers:
        if largest is None or n > largest:
            second = largest
            largest = n
        elif n != largest and (second is None or n > second):
            second = n
    return second

def q23():
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    answer = second_largest(numbers)
    if answer is None:
        print("Second-largest distinct number does not exist")
    else:
        print("Second-largest:", answer)



# Q24. Merge two lists without duplicates.
def q24():
    a = input("Enter first list values: ").split()
    b = input("Enter second list values: ").split()
    result = []

    for item in a + b:
        if item not in result:
            result.append(item)

    print("Merged list without duplicates:", result)


# Q25. Find second-largest and second-smallest distinct elements.
def q25():
    numbers = list(map(int, input("Enter numbers: ").split()))
    unique = []
    for n in numbers:
        if n not in unique:
            unique.append(n)

    if len(unique) < 2:
        print("Need at least two distinct numbers")
    else:
        smallest = second_smallest = None
        largest = second_largest = None

        for n in unique:
            if smallest is None or n < smallest:
                second_smallest = smallest
                smallest = n
            elif second_smallest is None or n < second_smallest:
                second_smallest = n

            if largest is None or n > largest:
                second_largest = largest
                largest = n
            elif second_largest is None or n > second_largest:
                second_largest = n

        print("Second-smallest:", second_smallest)
        print("Second-largest:", second_largest)


# Q26. Rotate a list to the left by k positions.
def q26():
    numbers = input("Enter list values: ").split()
    k = int(input("Enter k: "))

    if len(numbers) == 0:
        print("Empty list")
    else:
        k = k % len(numbers)
        result = numbers[k:] + numbers[:k]
        print("Left rotated list:", result)


# Q27. Separate even and odd numbers into two lists.
def q27():
    numbers = list(map(int, input("Enter numbers: ").split()))
    even = []
    odd = []

    for n in numbers:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)

    print("Even numbers:", even)
    print("Odd numbers:", odd)


# Q28. Find common elements between two lists.
def q28():
    a = input("Enter first list values: ").split()
    b = input("Enter second list values: ").split()
    common = []

    for item in a:
        if item in b and item not in common:
            common.append(item)

    print("Common elements:", common)



# Q29. Count frequency of each element in a tuple.
def q29():
    values = (1, 2, 2, 3, 1, 4, 2, 5)
    frequency = {}

    for item in values:
        if item in frequency:
            frequency[item] += 1
        else:
            frequency[item] = 1

    print("Tuple:", values)
    print("Frequency:", frequency)


# Q30. Find union, intersection and difference of two sets.
def q30():
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}

    print("Set A:", a)
    print("Set B:", b)
    print("Union:", a | b)
    print("Intersection:", a & b)
    print("A - B:", a - b)
    print("B - A:", b - a)


# Q31. Check whether one set is a subset of another.
def q31():
    a = {1, 2}
    b = {1, 2, 3, 4}

    print("Set A:", a)
    print("Set B:", b)
    if a.issubset(b):
        print("A is a subset of B")
    else:
        print("A is not a subset of B")



# Q32. Count frequency of words in a sentence.
def q32():
    sentence = input("Enter a sentence: ").lower()
    frequency = {}

    for word in sentence.split():
        word = word.strip(".,!?;:")
        if word != "":
            if word in frequency:
                frequency[word] += 1
            else:
                frequency[word] = 1

    print("Word frequency:", frequency)


# Q33. Create a dictionary from two lists.
def q33():
    keys = ["name", "age", "city"]
    values = ["Amit", 20, "Nashik"]
    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    print("Dictionary:", result)


# Q34. Sort a dictionary by its values in ascending order.
def q34():
    data = {"Amit": 75, "Neha": 90, "Ravi": 65, "Priya": 85}
    items = list(data.items())

    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i][1] > items[j][1]:
                items[i], items[j] = items[j], items[i]

    result = {}
    for key, value in items:
        result[key] = value

    print("Original dictionary:", data)
    print("Sorted dictionary:", result)



# Q35. Read a text file and count lines, words and characters.
def q35():
    filename = input("Enter file name (example: sample.txt): ")
    try:
        file = open(filename, "r")
        content = file.read()
        file.close()

        lines = content.splitlines()
        words = content.split()
        print("Number of lines:", len(lines))
        print("Number of words:", len(words))
        print("Number of characters:", len(content))
    except FileNotFoundError:
        print("File not found. Create the file or enter a correct file name.")


# Q36. Copy only even-numbered lines from one file to another.
def q36():
    source = input("Enter source file name: ")
    destination = input("Enter destination file name: ")

    try:
        source_file = open(source, "r")
        lines = source_file.readlines()
        source_file.close()

        output_file = open(destination, "w")
        for i in range(1, len(lines) + 1):
            if i % 2 == 0:
                output_file.write(lines[i - 1])
        output_file.close()

        print("Even-numbered lines copied successfully")
    except FileNotFoundError:
        print("Source file not found")



# Q37. Handle invalid integer input using try-except.
def q37():
    try:
        number = int(input("Enter an integer: "))
        print("You entered:", number)
    except ValueError:
        print("Invalid input. Please enter a whole number.")


# Q38. Handle file-not-found error while reading a file.
def q38():
    filename = input("Enter file name: ")
    try:
        file = open(filename, "r")
        print(file.read())
        file.close()
    except FileNotFoundError:
        print("Error: File does not exist")



# Q39. Generate a random password using random and string modules.
def q39():
    import random
    import string

    length = int(input("Enter password length (minimum 4): "))
    if length < 4:
        print("Password length must be at least 4")
        return

    password_chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    all_chars = string.ascii_letters + string.digits + string.punctuation
    for i in range(length - 4):
        password_chars.append(random.choice(all_chars))

    random.shuffle(password_chars)
    password = ""
    for ch in password_chars:
        password += ch

    print("Generated password:", password)


# Q40. Calculate number of days between two dates using datetime.
def q40():
    from datetime import datetime

    try:
        date1 = input("Enter first date (DD-MM-YYYY): ")
        date2 = input("Enter second date (DD-MM-YYYY): ")

        d1 = datetime.strptime(date1, "%d-%m-%Y")
        d2 = datetime.strptime(date2, "%d-%m-%Y")

        difference = d2 - d1
        print("Number of days:", abs(difference.days))
    except ValueError:
        print("Invalid date. Use DD-MM-YYYY format.")



programs = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5,
    6: q6, 7: q7, 8: q8, 9: q9, 10: q10,
    11: q11, 12: q12, 13: q13, 14: q14, 15: q15,
    16: q16, 17: q17, 18: q18, 19: q19, 20: q20,
    21: q21, 22: q22, 23: q23, 24: q24, 25: q25,
    26: q26, 27: q27, 28: q28, 29: q29, 30: q30,
    31: q31, 32: q32, 33: q33, 34: q34, 35: q35,
    36: q36, 37: q37, 38: q38, 39: q39, 40: q40
}

while True:
    print("\\n========== PYTHON PRACTICAL MENU ==========")
    print("Enter question number from 1 to 40")
    print("Enter 0 to exit")

    try:
        choice = int(input("Select question: "))
    except ValueError:
        print("Please enter a valid number")
        continue

    if choice == 0:
        print("Program ended")
        break
    elif choice in programs:
        print("\\nRunning Question", choice)
        programs[choice]()
    else:
        print("Invalid question number")
