from __future__ import annotations

from collections.abc import Sequence
import doctest
from math import cos, pi, sin


class FFT:
    def __init__(
        self,
        poly_a: Sequence[complex] | None = None,
        poly_b: Sequence[complex] | None = None,
    ) -> None:
        self.poly_a: list[complex] = list(poly_a) if poly_a is not None else []
        self.poly_b: list[complex] = list(poly_b) if poly_b is not None else []

    def __dft(self, which: Sequence[complex]) -> list[complex]:
        n = len(which)
        if n <= 1:
            return list(which)

        even = self.__dft(which[0::2])
        odd = self.__dft(which[1::2])

        combined: list[complex] = [0j] * n
        for k in range(n // 2):
            angle = -2.0 * pi * k / n
            twiddle = complex(cos(angle), sin(angle)) * odd[k]
            combined[k] = even[k] + twiddle
            combined[k + n // 2] = even[k] - twiddle
        return combined

    def __multiply(self) -> list[complex]:
        """Multiply polynomials ``poly_a`` and ``poly_b`` using radix-2 FFT.

        >>> [round(x.real, 6) for x in FFT([1, 2], [3, 4]).multiply()]
        [3.0, 10.0, 8.0]
        """
        size = 1
        target_len = len(self.poly_a) + len(self.poly_b) - 1
        while size < target_len:
            size <<= 1

        padded_a: list[complex] = [complex(x) for x in self.poly_a] + [0j] * (
            size - len(self.poly_a)
        )
        padded_b: list[complex] = [complex(x) for x in self.poly_b] + [0j] * (
            size - len(self.poly_b)
        )

        dft_a = self.__dft(padded_a)
        dft_b = self.__dft(padded_b)

        prod_dft: list[complex] = [dft_a[i] * dft_b[i] for i in range(size)]
        inv_dft = self.__dft([x.conjugate() for x in prod_dft])
        return [x.conjugate() / size for x in inv_dft[:target_len]]

    def multiply(self) -> list[complex]:
        return self.__multiply()

    def __str__(self) -> str:
        return str(self.__multiply())


if __name__ == "__main__":
    doctest.testmod()
