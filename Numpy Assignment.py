import numpy as np

# ============================================================
# NUMPY PRACTICAL: SOLUTIONS OF QUESTIONS 1 TO 40
# Each question is solved separately.
# ============================================================

# Q1. Create a NumPy array from a list [1, 2, 3, 4, 5].
print("\nQ1. Create array from list")
arr = np.array([1, 2, 3, 4, 5])
print(arr)

# Q2. Find the element at index 2.
print("\nQ2. Element at index 2")
arr = np.array([10, 20, 30, 40])
print(arr[2])  # Output: 30

# Q3. Create an array containing integers from 1 to 10.
print("\nQ3. Integers from 1 to 10")
arr = np.arange(1, 11)
print(arr)

# Q4. Create an array containing five zeros.
print("\nQ4. Five zeros")
arr = np.zeros(5, dtype=int)
print(arr)

# Q5. Create a 3 x 3 array containing only ones.
print("\nQ5. 3 x 3 ones")
arr = np.ones((3, 3), dtype=int)
print(arr)

# Q6. Find the shape of the given array.
print("\nQ6. Shape of array")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)  # Output: (2, 3)

# Q7. Find the number of dimensions of the array.
print("\nQ7. Number of dimensions")
arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.ndim)  # Output: 2

# Q8. Extract elements from index 1 to index 3 (index 3 excluded).
print("\nQ8. Slice from index 1 to 3")
arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])  # Output: [20 30 40]

# Q9. Multiply every element by 10.
print("\nQ9. Multiply every element by 10")
arr = np.array([1, 2, 3, 4, 5])
print(arr * 10)

# Q10. Find sum, mean, maximum and minimum.
print("\nQ10. Sum, mean, maximum and minimum")
arr = np.array([12, 5, 8, 20, 15])
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Q11. Extract only even numbers.
print("\nQ11. Even numbers")
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(arr[arr % 2 == 0])

# Q12. Sort the array in ascending order.
print("\nQ12. Sort array")
arr = np.array([5, 2, 8, 1, 9, 3])
print(np.sort(arr))

# Q13. Find indices of elements greater than 50.
print("\nQ13. Indices of values greater than 50")
arr = np.array([10, 60, 30, 80, 45, 90])
print(np.where(arr > 50)[0])

# Q14. Reshape a 1D array into a 2 x 3 array.
print("\nQ14. Reshape into 2 x 3")
arr = np.array([1, 2, 3, 4, 5, 6])
print(arr.reshape(2, 3))

# Q15. Perform element-wise addition, subtraction, multiplication and division.
print("\nQ15. Arithmetic operations on two arrays")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Q16. Perform matrix multiplication.
print("\nQ16. Matrix multiplication")
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.matmul(a, b))

# Q17. Find the transpose of a matrix.
print("\nQ17. Transpose")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.T)

# Q18. Replace all values greater than 3 with 100.
print("\nQ18. Replace values greater than 3")
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print(arr)

# Q19. Create a 5 x 5 array from 1 to 25.
# Extract the second row and third column (positions are 1-based in the question).
print("\nQ19. Second row and third column")
arr = np.arange(1, 26).reshape(5, 5)
print("Full array:\n", arr)
print("Second row:", arr[1, :])
print("Third column:", arr[:, 2])

# Q20. Find row sums, column sums, overall mean and values greater than 45.
print("\nQ20. Matrix calculations")
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Row sums:", np.sum(arr, axis=1))
print("Column sums:", np.sum(arr, axis=0))
print("Overall mean:", np.mean(arr))
print("Values greater than 45:", arr[arr > 45])

# Q21. Create all even numbers from 2 to 20.
print("\nQ21. Even numbers from 2 to 20")
arr = np.arange(2, 21, 2)
print(arr)

# Q22. Create 10 equally spaced values between 0 and 1.
print("\nQ22. Ten equally spaced values")
arr = np.linspace(0, 1, 10)
print(arr)

# Q23. Find the index of the maximum value.
print("\nQ23. Index of maximum value")
arr = np.array([3, 7, 2, 9, 4, 8])
print(np.argmax(arr))  # Output: 3

# Q24. Reverse the array.
print("\nQ24. Reverse array")
arr = np.array([10, 20, 30, 40, 50])
print(arr[::-1])

# Q25. Find unique values.
print("\nQ25. Unique values")
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print(np.unique(arr))

# Q26. Count elements greater than 25.
print("\nQ26. Count values greater than 25")
arr = np.array([10, 30, 15, 40, 25, 50])
print(np.sum(arr > 25))

# Q27. Convert a 1D array into a 3 x 3 array.
print("\nQ27. Convert into 3 x 3")
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr.reshape(3, 3))

# Q28. Flatten a 2D array into a 1D array.
print("\nQ28. Flatten array")
arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.flatten())

# Q29. Concatenate two arrays.
print("\nQ29. Concatenate arrays")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.concatenate((a, b)))

# Q30. Split an array into three equal parts.
print("\nQ30. Split into three equal parts")
arr = np.array([1, 2, 3, 4, 5, 6])
parts = np.split(arr, 3)
for part in parts:
    print(part)

# Q31. Find standard deviation.
print("\nQ31. Standard deviation")
arr = np.array([10, 20, 30, 40, 50])
print(np.std(arr))

# Q32. Find variance.
print("\nQ32. Variance")
arr = np.array([2, 4, 6, 8, 10])
print(np.var(arr))

# Q33. Calculate cumulative sum.
print("\nQ33. Cumulative sum")
arr = np.array([1, 2, 3, 4, 5])
print(np.cumsum(arr))

# Q34. Calculate cumulative product.
print("\nQ34. Cumulative product")
arr = np.array([1, 2, 3, 4, 5])
print(np.cumprod(arr))

# Q35. Replace all odd numbers with -1.
print("\nQ35. Replace odd numbers with -1")
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print(arr)

# Q36. Find the maximum value in each row.
print("\nQ36. Maximum in each row")
arr = np.array([[1, 5, 3], [8, 2, 6], [4, 9, 7]])
print(np.max(arr, axis=1))

# Q37. Find the minimum value in each column.
print("\nQ37. Minimum in each column")
arr = np.array([[5, 2, 8], [1, 7, 3], [6, 4, 9]])
print(np.min(arr, axis=0))

# Q38. Create a 4 x 4 identity matrix.
print("\nQ38. 4 x 4 identity matrix")
print(np.eye(4, dtype=int))

# Q39. Generate a 3 x 3 matrix of random integers from 1 to 20 (inclusive).
print("\nQ39. Random 3 x 3 matrix")
print(np.random.randint(1, 21, size=(3, 3)))

# Q40. Find common elements in two arrays.
print("\nQ40. Common elements")
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])
print(np.intersect1d(a, b))


# ============================================================
# EXERCISES: STUDENT DATA
# The question did not include the original student matrix.
# The following is SAMPLE DATA. Replace it with your given data.
#
# Columns: Age, Math marks, Science marks
# Names are stored separately to keep the data simple.
# ============================================================

student_names = np.array(["Amit", "Neha", "Ravi", "Priya", "Sohan"])
students = np.array([
    [18, 95, 82],
    [19, 78, 70],
    [17, 88, 91],
    [20, 92, 68],
    [18, 75, 79]
])

# Column positions in the students array:
# Age = 0, Math = 1, Science = 2

# Exercise 1. Get the shape of the matrix.
print("\nExercise 1. Shape of student matrix")
print(students.shape)

# Exercise 2. Find the average age of students.
print("\nExercise 2. Average age")
print(np.mean(students[:, 0]))

# Exercise 3. Extract the Math marks of all students.
print("\nExercise 3. Math marks")
print(students[:, 1])

# Exercise 4. Find the highest Science mark.
print("\nExercise 4. Highest Science mark")
print(np.max(students[:, 2]))

# Exercise 5. Get details of students who scored more than 90 in Math.
print("\nExercise 5. Students scoring more than 90 in Math")
for i in range(len(students)):
    if students[i, 1] > 90:
        print("Name:", student_names[i],
              "Age:", students[i, 0],
              "Math:", students[i, 1],
              "Science:", students[i, 2])

# Exercise 6. Increase the Math marks of all students by 5.
print("\nExercise 6. Math marks after adding 5")
students[:, 1] = students[:, 1] + 5
print(students[:, 1])

# Exercise 7. Find how many students are younger than 19.
print("\nExercise 7. Students younger than 19")
print(np.sum(students[:, 0] < 19))

# Exercise 8. Calculate average marks in each subject (column-wise mean).
print("\nExercise 8. Average marks in each subject")
print("Math average:", np.mean(students[:, 1]))
print("Science average:", np.mean(students[:, 2]))

# Exercise 9. Get data of students who scored at least 80 in both subjects.
print("\nExercise 9. Students scoring at least 80 in both subjects")
for i in range(len(students)):
    if students[i, 1] >= 80 and students[i, 2] >= 80:
        print("Name:", student_names[i],
              "Age:", students[i, 0],
              "Math:", students[i, 1],
              "Science:", students[i, 2])

# Exercise 10. Replace all Science marks below 75 with 0.
print("\nExercise 10. Science marks after replacement")
students[students[:, 2] < 75, 2] = 0
print(students[:, 2])
