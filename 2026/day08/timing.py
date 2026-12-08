import sys
import time

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            finish = time.perf_counter()
            print(f'{func.__name__}: {(finish - start):.3f} s', file=sys.stderr)
    return wrapper
