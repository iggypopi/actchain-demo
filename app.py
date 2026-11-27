"""Tiny demo app so the CI workflow has something real to test."""


def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    print(add(2, 3))
