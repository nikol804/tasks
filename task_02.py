def coincidence(lst=None, rng=None):
    if lst is None or rng is None:
        return []

    result = []
    for item in lst:
        if isinstance(item, (int, float)):
            if rng.start <= item < rng.stop:
                result.append(item)
    return result


if __name__ == "__main__":
    test1 = coincidence([1, 2, 3, 4, 5], range(3, 6))
    test2 = coincidence()
    test3 = coincidence([None, 1, 'foo', 4, 2, 2.5], range(1, 4))

    print("Test 1:", test1)
    print("Test 2:", test2)
    print("Test 3:", test3)  