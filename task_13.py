import time
from collections import OrderedDict

def cached(max_size=None, seconds=None):
    if max_size is not None and not isinstance(max_size, int):
        max_size = None
    if seconds is not None and not isinstance(seconds, int):
        seconds = None

    def decorator(func):
        cache = OrderedDict()

        def wrapper(*args, **kwargs):
            key = (args, frozenset(sorted(kwargs.items())))

            current_time = time.time()

            if seconds is not None:
                expired_keys = []
                for k, (_, timestamp) in cache.items():
                    if current_time - timestamp > seconds:
                        expired_keys.append(k)
                for k in expired_keys:
                    del cache[k]

            if key in cache:
                result, _ = cache[key]
                cache.move_to_end(key)
                return result

            result = func(*args, **kwargs)

            cache[key] = (result, current_time)

            if max_size is not None and len(cache) > max_size:
                cache.popitem(last=False)

            return result

        return wrapper
    return decorator

if __name__ == "__main__":
    @cached(max_size=3, seconds=10)
    def slow_function(x):
        print(f"Вычисляю для {x}...")
        return x ** 2

    print("Первый вызов:")
    print(slow_function(2))

    print("\nПовторный вызов:")
    print(slow_function(2))

    print("\nДобавляем больше вызовов:")
    print(slow_function(3))
    print(slow_function(4))
    print(slow_function(5))
    print(slow_function(2))

    print("\nЖдем 11 секунд...")
    time.sleep(11)

    print("\nПосле ожидания:")
    print(slow_function(2))
