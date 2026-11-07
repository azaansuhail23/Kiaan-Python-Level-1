# Ques : Print your name 5 times using recursion

"""
for i in range(0,5):
    print("Kiaan")

"""


def name(n):
    # Base Case : Stopping condition
    if n == 0:
        return

    print("Kiaan")

    name(n - 1)


name(5)  # Calling a recursive function
