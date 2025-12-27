class EvenNumbers:
    def __init__(self, n):
        self.n = n
        self.current = 0
        self.generated = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.generated >= self.n:
            raise StopIteration

        result = 2 * self.current
        self.current += 1
        self.generated += 1

        return result

if __name__ == "__main__":
    evens = EvenNumbers(5)
    print("Четные числа:")
    for num in evens:
        print(num)

    print("\nТест с n=3:")
    evens2 = EvenNumbers(3)
    for num in evens2:
        print(num)

    print("\nТест с n=1:")
    evens3 = EvenNumbers(1)
    for num in evens3:
        print(num)
