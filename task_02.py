import random

def get_numbers_ticket(min: int, max:int, quantity:int) -> list:
    numbers = []
    if(min < 1 or max > 1000 or quantity > max - min + 1):
        return numbers
    while(len(numbers) != quantity):
        random_number = random.randint(min, max)
        if(random_number not in numbers):
           numbers.append(random_number)
    numbers.sort()
    return numbers