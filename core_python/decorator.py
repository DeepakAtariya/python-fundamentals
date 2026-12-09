# Decorators

from typing import Callable

def log_call[**P, R](function: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("calling the function")
        result = function(*args, **kwargs)
        print("finished the function")
        return result
    return wrapper

@log_call
def sum(a: int, b: int) -> int:
    return a+b

print(sum(1,2))

# Decorator task : Exercise: Write a decorator called timer that prints how long a function takes to execute.

import time

from functools import wraps

def timer[**P, R](function: Callable[P, R]) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start_time = time.time()
        result = function(*args, **kwargs)
        end_time = time.time() - start_time
        print(f"{function.__name__} executed in {end_time:.3f}s")
        return result
    return wrapper

@timer
def slow_function():
    for _ in range(1000000):
        pass

print(slow_function.__name__)
slow_function()