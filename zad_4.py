def show_every_second(numbers):
    for i in range (0, len(numbers), 2):
        print(numbers[i])

# test
numbers = list(range(10))
show_every_second(numbers)
