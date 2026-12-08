import sys
import time

total_time = 0

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            global total_time
            total_time += elapsed
            print(f'{func.__name__}: {(elapsed):.3f} s', file=sys.stderr)

    return wrapper

def print_total_time():
    print(f'Total time: {total_time:.3f} s', file=sys.stderr)
