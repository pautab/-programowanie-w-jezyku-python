def show_even_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            print (number)

show_even_numbers(list(range(1, 11)))
