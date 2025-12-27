def sort_list(list):
    if not list:
        return []

    min_val = min(list)
    max_val = max(list)

    result = []
    for num in list:
        if num == min_val:
            result.append(max_val)
        elif num == max_val:
            result.append(min_val)
        else:
            result.append(num)

    result.append(min_val)
    return result
