from functools import wraps
from time import perf_counter


def log_execution_time(operation_name: str):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            start = perf_counter()

            result = func(*args, **kwargs)

            elapsed = perf_counter() - start

            print(
                f"[PERF] {operation_name}: "
                f"{elapsed:.3f}s"
            )

            return result

        return wrapper

    return decorator