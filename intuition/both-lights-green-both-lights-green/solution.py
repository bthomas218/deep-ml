def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    n = len(log)
    light1 = 0
    light2 = 0
    both = 0
    for l1, l2 in log:
        light1 += l1
        light2 += l2
        if l1 and l2:
            both += 1
    return both / n
