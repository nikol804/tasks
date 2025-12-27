def max_odd(array):
    max_odd_num = None

    for item in array:
        if isinstance(item, (int, float)):
            if item % 2 != 0:
                if max_odd_num is None or item > max_odd_num:
                    max_odd_num = item

    return max_odd_num
