
# Q1. Even or Odd Function
def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("Q1:", is_even(10))


# Q2. Largest of Two Numbers
def largest(a, b):
    if a > b:
        return a
    else:
        return b

print("Q2:", largest(10, 20))


# Q3. Print Numbers
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

print("Q3:")
print_numbers(5)


# Q4. Sum of Numbers
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("Q4:", sum_n(5))


# Q5. Multiplication Table
def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

print("Q5:")
table(5)


# Q6. Count Even Numbers
def count_even(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count

print("Q6:", count_even([1, 2, 3, 4, 6]))


# Q7. Find Maximum Without Using max()
def find_max(numbers):
    maximum = numbers[0]
    for n in numbers:
        if n > maximum:
            maximum = n
    return maximum

print("Q7:", find_max([10, 25, 5, 40, 15]))


# Q11. FizzBuzz
def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

print("Q11:")
fizzbuzz()


# Q12. Palindrome Checker
def palindrome(s):
    return s == s[::-1]

print("Q12:", palindrome("madam"))


# Q13. Count Vowels
def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count

print("Q13:", count_vowels("Hello World"))


# Q14. Second Largest Without Using sort()
def second_largest(numbers):
    first = float('-inf')
    second = float('-inf')

    for n in numbers:
        if n > first:
            second = first
            first = n
        elif first > n > second:
            second = n

    if second == float('-inf'):
        return "No second largest number"

    return second

print("Q14:", second_largest([10, 20, 40, 30]))


# Q15. Guessing Game
import random

def guessing_game():
    number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == number:
            print("Correct! You won.")
            break
        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")

# Call the function to play the game
# guessing_game()


# Q16. Grade Calculator
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print("Q16:", grade(85))


