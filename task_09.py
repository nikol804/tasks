def connect_dicts(dict1, dict2):
    sum1 = sum(dict1.values())
    sum2 = sum(dict2.values())

    if sum1 > sum2:
        primary = dict1
        secondary = dict2
    else:
        primary = dict2
        secondary = dict1

    result = {}

    for key, value in primary.items():
        if value >= 10:
            result[key] = value

    for key, value in secondary.items():
        if value >= 10 and key not in result:
            result[key] = value

    sorted_result = {}
    for key, value in sorted(result.items(), key=lambda item: item[1]):
        sorted_result[key] = value

    return sorted_result

print(connect_dicts({ "a": 2, "b": 12 }, { "c": 11, "e": 5 }))
print(connect_dicts({ "a": 13, "b": 9, "d": 11 }, { "c": 12, "a": 15 }))
print(connect_dicts({ "a": 14, "b": 12 }, { "c": 11, "a": 15 }))
