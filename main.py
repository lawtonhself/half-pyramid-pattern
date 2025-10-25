# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 14: Print a downward half-pyramid pattern of stars

for i in range(5, 0, -1):
    for j in range(1):
        print("* " * i, end="")
    print()
