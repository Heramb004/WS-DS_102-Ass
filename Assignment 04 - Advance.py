
# Q1. Check whether a number is even or odd
def q1():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")


# Q2. Find the largest of three numbers
def q2():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    if a >= b and a >= c:
        largest = a
    elif b >= a and b >= c:
        largest = b
    else:
        largest = c

    print("Largest number =", largest)


# Q3. Check whether a number is prime
def q3():
    number = int(input("Enter a number: "))

    if number <= 1:
        print(number, "is not a prime number")
    else:
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break

        if is_prime:
            print(number, "is a prime number")
        else:
            print(number, "is not a prime number")


# Q4. Print Fibonacci series up to n terms
def q4():
    n = int(input("Enter number of terms: "))
    first = 0
    second = 1

    if n <= 0:
        print("Enter a positive number of terms")
    else:
        for i in range(n):
            print(first, end=" ")
            next_number = first + second
            first = second
            second = next_number
        print()


# Q5. Find factorial using a loop
def q5():
    number = int(input("Enter a non-negative number: "))

    if number < 0:
        print("Factorial is not defined for negative numbers")
    else:
        factorial = 1
        for i in range(1, number + 1):
            factorial = factorial * i
        print("Factorial =", factorial)


# Q6. Reverse a string without using [::-1]
def q6():
    text = input("Enter a string: ")
    reverse = ""

    for character in text:
        reverse = character + reverse

    print("Reversed string:", reverse)


# Q7. Check whether a string is a palindrome
def q7():
    text = input("Enter a string: ")
    reverse = ""

    for character in text:
        reverse = character + reverse

    if text == reverse:
        print("The string is a palindrome")
    else:
        print("The string is not a palindrome")


# Q8. Count vowels and consonants in a string
def q8():
    text = input("Enter a string: ")
    vowels = 0
    consonants = 0

    for character in text.lower():
        if character >= 'a' and character <= 'z':
            if character in "aeiou":
                vowels = vowels + 1
            else:
                consonants = consonants + 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)


# Q9. Find the sum of all elements in a list
def q9():
    numbers = []
    n = int(input("How many numbers? "))

    for i in range(n):
        value = int(input("Enter number: "))
        numbers.append(value)

    total = 0
    for value in numbers:
        total = total + value

    print("List:", numbers)
    print("Sum =", total)


# Q10. Find largest and smallest without max() or min()
def q10():
    numbers = []
    n = int(input("How many numbers? "))

    for i in range(n):
        value = int(input("Enter number: "))
        numbers.append(value)

    if len(numbers) == 0:
        print("The list is empty")
    else:
        largest = numbers[0]
        smallest = numbers[0]

        for value in numbers:
            if value > largest:
                largest = value
            if value < smallest:
                smallest = value

        print("Largest =", largest)
        print("Smallest =", smallest)


# Q11. Remove duplicate elements from a list
def q11():
    numbers = []
    n = int(input("How many elements? "))

    for i in range(n):
        value = int(input("Enter element: "))
        numbers.append(value)

    unique_numbers = []
    for value in numbers:
        if value not in unique_numbers:
            unique_numbers.append(value)

    print("Original list:", numbers)
    print("List without duplicates:", unique_numbers)


# Q12. Count how many times each element appears using a dictionary
def q12():
    numbers = []
    n = int(input("How many elements? "))

    for i in range(n):
        value = int(input("Enter element: "))
        numbers.append(value)

    frequency = {}
    for value in numbers:
        if value in frequency:
            frequency[value] = frequency[value] + 1
        else:
            frequency[value] = 1

    print("Element counts:", frequency)


# Q13. Find the second-largest distinct number in a list
def q13():
    numbers = []
    n = int(input("How many numbers? "))

    for i in range(n):
        value = int(input("Enter number: "))
        numbers.append(value)

    unique_numbers = []
    for value in numbers:
        if value not in unique_numbers:
            unique_numbers.append(value)

    if len(unique_numbers) < 2:
        print("Second-largest number does not exist")
    else:
        largest = unique_numbers[0]
        second_largest = None

        for value in unique_numbers:
            if value > largest:
                second_largest = largest
                largest = value
            elif second_largest is None or (value > second_largest and value != largest):
                second_largest = value

        print("Second-largest number =", second_largest)


# Q14. Sort a list without sort() or sorted() - Bubble Sort
def q14():
    numbers = []
    n = int(input("How many numbers? "))

    for i in range(n):
        value = int(input("Enter number: "))
        numbers.append(value)

    for i in range(len(numbers)):
        for j in range(0, len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                temp = numbers[j]
                numbers[j] = numbers[j + 1]
                numbers[j + 1] = temp

    print("Sorted list:", numbers)


# Q15. Function that returns only even numbers from a list
def q15():
    def get_even_numbers(numbers):
        even_numbers = []
        for value in numbers:
            if value % 2 == 0:
                even_numbers.append(value)
        return even_numbers

    numbers = []
    n = int(input("How many numbers? "))

    for i in range(n):
        value = int(input("Enter number: "))
        numbers.append(value)

    result = get_even_numbers(numbers)
    print("Even numbers:", result)


# Q16. Find the frequency of each character in a string
def q16():
    text = input("Enter a string: ")
    frequency = {}

    for character in text:
        if character in frequency:
            frequency[character] = frequency[character] + 1
        else:
            frequency[character] = 1

    print("Character frequency:")
    for character in frequency:
        print(repr(character), ":", frequency[character])


# Q17. Check whether two strings are anagrams
def q17():
    first = input("Enter first string: ").lower().replace(" ", "")
    second = input("Enter second string: ").lower().replace(" ", "")

    if len(first) != len(second):
        print("The strings are not anagrams")
    else:
        first_count = {}
        second_count = {}

        for character in first:
            if character in first_count:
                first_count[character] = first_count[character] + 1
            else:
                first_count[character] = 1

        for character in second:
            if character in second_count:
                second_count[character] = second_count[character] + 1
            else:
                second_count[character] = 1

        if first_count == second_count:
            print("The strings are anagrams")
        else:
            print("The strings are not anagrams")


# Q18. Find all duplicate values in a list
def q18():
    numbers = []
    n = int(input("How many elements? "))

    for i in range(n):
        value = int(input("Enter element: "))
        numbers.append(value)

    duplicates = []
    for value in numbers:
        if numbers.count(value) > 1 and value not in duplicates:
            duplicates.append(value)

    print("Duplicate values:", duplicates)


# Q19. Find the longest word in a sentence
def q19():
    sentence = input("Enter a sentence: ")
    words = sentence.split()

    if len(words) == 0:
        print("No words found")
    else:
        longest_word = words[0]

        for word in words:
            if len(word) > len(longest_word):
                longest_word = word

        print("Longest word:", longest_word)
        print("Length:", len(longest_word))


# Q20. Student marks, total, percentage, grade and pass/fail
def q20():
    total = 0
    failed = False

    for i in range(1, 6):
        marks = float(input("Enter marks for subject " + str(i) + " (out of 100): "))

        while marks < 0 or marks > 100:
            print("Please enter marks between 0 and 100.")
            marks = float(input("Enter marks for subject " + str(i) + ": "))

        total = total + marks

        if marks < 35:
            failed = True

    percentage = total / 5

    print("\\nTotal marks:", total, "/ 500")
    print("Percentage:", percentage, "%")

    if failed:
        grade = "F"
        result = "Fail"
    elif percentage >= 90:
        grade = "A+"
        result = "Pass"
    elif percentage >= 80:
        grade = "A"
        result = "Pass"
    elif percentage >= 70:
        grade = "B"
        result = "Pass"
    elif percentage >= 60:
        grade = "C"
        result = "Pass"
    else:
        grade = "D"
        result = "Pass"

    print("Grade:", grade)
    print("Result:", result)


# Main menu: select any one question to run separately
programs = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5,
    6: q6, 7: q7, 8: q8, 9: q9, 10: q10,
    11: q11, 12: q12, 13: q13, 14: q14, 15: q15,
    16: q16, 17: q17, 18: q18, 19: q19, 20: q20
}

while True:
    print("\\n========== PYTHON PRACTICAL MENU ==========")
    for question in range(1, 21):
        print("Q" + str(question) + ". Run Question " + str(question))
    print("0. Exit")

    choice = int(input("Enter question number (0-20): "))

    if choice == 0:
        print("Program closed.")
        break
    elif choice in programs:
        print("\\n--- Running Q" + str(choice) + " ---")
        programs[choice]()
    else:
        print("Invalid choice. Please enter a number from 0 to 20.")
