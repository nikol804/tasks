def multiply_numbers(inputs=None):
    if inputs is None:
        return None

    digits = []

    if isinstance(inputs, list):
        for item in inputs:
            item_str = str(item)
            for char in item_str:
                if char.isdigit():
                    digits.append(int(char))

    else:
        inputs_str = str(inputs)
        for char in inputs_str:
            if char.isdigit():
                digits.append(int(char))

    if not digits:
        return None
    result = 1
    for digit in digits:
        result = result * digit

    return result

print(multiply_numbers())
print(multiply_numbers('ss'))
print(multiply_numbers('1234'))
print(multiply_numbers('sssdd34'))
print(multiply_numbers(2.3))
print(multiply_numbers([5, 6, 4]))
