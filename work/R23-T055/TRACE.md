# R23-T055 - tracing `maths/chinese_remainder_theorem.py`

Traced by hand and by printing each recursive call (equivalent to stepping with `pdb`).

## extended_euclid(10, 6)

The function recurses on `(b, a % b)` until `b == 0`, then each level returns `(y, x - k*y)` with `k = a // b`.

| depth | call | b == 0? | `a % b` | k = `a // b` | x, y from deeper call | returns `(y, x - k*y)` |
|---|---|---|---|---|---|---|
| 0 | (10, 6) | no | 4 | 1 | x=1, y=-1 | (-1, 1 - 1*(-1)) = **(-1, 2)** |
| 1 | (6, 4) | no | 2 | 1 | x=0, y=1 | (1, 0 - 1*1) = (1, -1) |
| 2 | (4, 2) | no | 0 | 2 | x=1, y=0 | (0, 1 - 2*0) = (0, 1) |
| 3 | (2, 0) | yes | - | - | - | (1, 0) |

Check: 10*(-1) + 6*2 = 2 = gcd(10, 6). 

## chinese_remainder_theorem(5, 1, 7, 3)

| step | value |
|---|---|
| `extended_euclid(5, 7)` | (3, -2)  (5*3 + 7*(-2) = 1) |
| m = 5*7 | 35 |
| n = r2*x*n1 + r1*y*n2 | 3*3*5 + 1*(-2)*7 = 45 - 14 = 31 |
| `(n % m + m) % m` | 31 |

31 % 5 = 1 and 31 % 7 = 3, as required.

## Surprise: non-coprime moduli silently give a wrong answer

`chinese_remainder_theorem(6, 1, 4, 3)` returns 14. The `extended_euclid(6, 4)` result is (1, -1), which gives 6*1 + 4*(-1) = 2, not 1, so the "inverse" trick breaks. 14 % 6 = 2 and 14 % 4 = 2, while the wanted remainders are 1 and 3 (a correct answer, 7, exists). The existing doctest only records the 14 without saying it is wrong.

## Doctests added

- `extended_euclid(2, 0)`, `(4, 2)`, `(6, 4)` = the intermediate results in the table above.
- `10*x + 6*y == 2` for `extended_euclid(10, 6)`.
- Non-coprime case: remainders `(2, 2)` for `(6, 1, 4, 3)`, documented as behaviour, plus the coprime case `(5, 1, 7, 3)` giving `(1, 3)`.
