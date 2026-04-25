# Write a Python program to simulate the Josephus Problem. 
def josephus(n, k):
    people = list(range(1, n+1))
    index = 0

    while len(people) > 1:
        index = (index + k - 1) % len(people)
        people.pop(index)

    return people[0]


print("Survivor:", josephus(7,3))