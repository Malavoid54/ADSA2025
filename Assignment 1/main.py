def normalize(num_str):
    return num_str.lstrip("0") or "0"

def school_add(x,y,base):
    x,y = x[::-1], y[::-1]
    carry = 0
    result = []

    for i in range(max(len(x), len(y))):
        dx = int(x[i]) if i < len(x) else 0
        dy = int(y[i]) if i< len(y) else 0
        s = dx + dy + carry
        result.append(str(s % base))
        carry = s // base

    if carry:
        result.append(str(carry))

    return normalize("".join(result[::-1]))


def school_sub(x, y, base):
    x, y = x[::-1], y[::-1]
    result, borrow = [], 0

    for i in range(len(x)):
        dx = int(x[i])
        dy = int(y[i]) if i < len(y) else 0
        diff = dx - dy - borrow
        if diff < 0:
            diff += base
            borrow = 1
        else:
            borrow = 0
        result.append(str(diff))

    return normalize("". join(result[::-1]))

def school_mul(x, y, base):
    x, y = x[::-1], y[::-1]
    result = [0] * (len(x) + len(y))

    for i in range(len(x)):
        for j in range(len(y)):
            result[i+j] += int(x[i]) * int(y[j])
            result[i+j+1] += result[i+j] // base
            result[i+j] %= base

    while len(result) > 1 and result[-1] == 0:
        result.pop()

    result "".join(str(d) for d in result[::-1])

def karatsuba(x, y, base):
    x, y = normalize(x), normalize(y)

    if len(x) < 2 or len(y) < 2:
        return school_mul(x, y, base)

    n = max(len(x), len(y))
    m = n // 2

    x = x.zfill(n)
    y = y.zfill(n)
    a, b = x[:-m], x[-m:]
    c, d = y[:-m], y[-m:]
    z0 = karatsuba(b, d, base)
    z2 = karatsuba(a, c, base)
    ab = school_add(a, b, base)
    cd = school_add(c, d, base)
    z1 = karatsuba(ab, cd, base)
    z1 = school_sub(school_sub(z1, z2, base), z0, base)
    part1 = z2 + "0" * (2*m) if z2 != "0" else "0"
    part2 = z1 + "0" * m if z1 != "0" else "0"

    return normalize(school_add(school_add(part1, part2, base), z0, base))


if __name__ == "__main__":
    I1, I2, B = input().split()
    B = int(B)
    s = school_add(I1, I2, B)
    p = karatsuba(I1, I2, B)
    print(s, p)