from typing import TypeVar

T = TypeVar("T")

def get_max(a: T, b: T) -> T:
    return a if a > b else b

print(get_max(10, 20))    # 20
print(get_max(4.5, 2.5))  # 4.5