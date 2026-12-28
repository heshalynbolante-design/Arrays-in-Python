import numpy as np

while True:
    elements1 = input("Enter number of elements: ")
    if elements1.isdigit() and int(elements1) > 0:
        break
    else:
        print("Please enter a valid positive integer.")

elements1 = int(elements1)
arr1 = np.zeros(elements1, dtype=int)

for i in range(len(arr1)):
    while True:
        try:
            x = int(input(f"Enter element {i + 1}: "))
            break
        except ValueError:
            print("Please enter a valid integer.")

    arr1[i] = x

arr1 = np.array_split(arr1, 3)
print("Split array: ",arr1)