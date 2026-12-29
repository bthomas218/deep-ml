import math

def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    if people > days:
        return 1
    return 1 - (math.factorial(days) / (days**people * math.factorial(days - people)))
