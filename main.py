from typing import LiteralString, Self, SupportsInt, override


class NumBottles:
    def __init__(self, n: int = 99, /) -> None:
        if n < 0:
            raise ValueError(n)
        self._num_bottles: int = n

        super().__init__()

    @override
    def __str__(self) -> str:
        n = self._num_bottles
        if n >= 2:
            return f"{n} bottles"
        elif n == 1:
            return "1 bottle"
        else:
            return "No more bottles"

    def __add__(self, other: SupportsInt) -> Self:
        self._num_bottles += int(other)
        return self

    def __sub__(self, other: SupportsInt) -> Self:
        self._num_bottles -= int(other)
        return self

    def __int__(self) -> int:
        return self._num_bottles

    def __gt__(self, other: object) -> bool:
        if isinstance(other, SupportsInt):
            return self._num_bottles > int(other)
        raise TypeError(type(other))


def on_the_wall(n: NumBottles):
    return f"{str(n)} of beer on the wall, {str(n).lower()} of beer."


def take_one_down(n: NumBottles) -> str:
    return f"Take one down and pass it around, {str(n).lower()} of beer on the wall."


def go_to_the_store() -> LiteralString:
    return "Go to the store and buy some more, 99 bottles of beer on the wall."


def main():
    n: NumBottles = NumBottles()
    while n > 0:
        print(on_the_wall(n))
        print(take_one_down(n - 1))
        n -= 1
    print(on_the_wall(n))
    print(go_to_the_store())


if __name__ == "__main__":
    main()
