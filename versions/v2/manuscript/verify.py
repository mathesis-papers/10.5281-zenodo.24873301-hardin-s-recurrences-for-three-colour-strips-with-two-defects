from fractions import Fraction
from itertools import product


COLOURS = range(3)
SPECS = {
    3: (5, (1, -18, 108, -216)),
    4: (5, (1, -27, 243, -729)),
    5: (8, (1, -45, 729, -4995, 13122, -14580, 5832)),
    6: (12, (1, -75, 2145, -29368, 205200, -803115, 1842183,
             -2460375, 1771470, -531441)),
    7: (15, (1, -126, 6345, -165456, 2474469, -22918302, 138045627,
             -554666940, 1494608922, -2659094568, 2986698420, -1913187600,
             531441000)),
}
ROW_SPECS = {2: (7, (1, -9, 27, -27)),
             3: (11, (1, -15, 81, -185, 162, -60, 8))}
EXPECTED = {3: -108, 4: 1026, 5: -11664, 6: 4251528, 7: 1275458400}
ROW_RESIDUALS = {2: -8, 3: -64}
WIDTH_FIVE_PREFIX = (12, 1171, 35825, 848937, 17724789, 342532665,
                     6279934941, 110801828529)


def pattern(word):
    labels = {}
    return tuple(labels.setdefault(colour, len(labels)) for colour in word)


def horizontal(row):
    return sum(left == right for left, right in zip(row, row[1:]))


def transfer(width):
    rows = tuple(product(COLOURS, repeat=width))
    patterns = sorted({pattern(row[1:]) for row in rows})
    states = [(word, defects) for word in patterns for defects in range(3)
              if horizontal(word) <= defects]
    index = {state: position for position, state in enumerate(states)}
    tails = [(pattern(row[1:]), horizontal(row)) for row in rows]
    size = len(states)
    initial = [0] * size
    matrix = [[0] * size for _ in states]
    for tail, within in tails:
        if within <= 2:
            initial[index[tail, within]] += 1
    for position, (word, defects) in enumerate(states):
        for row, (tail, within) in zip(rows, tails):
            cross = sum(old == new for old, new in zip(word, row[:-1]))
            total = defects + within + cross
            if total <= 2:
                matrix[position][index[tail, total]] += 1
    return states, initial, matrix


def advance(weights, matrix):
    return [sum(weight * entry for weight, entry in zip(weights, column))
            for column in zip(*matrix)]


def trim(polynomial):
    while polynomial and not polynomial[-1]:
        polynomial.pop()
    return polynomial


def reduced_denominator_degree(numerator, denominator):
    divisor = list(map(Fraction, denominator))
    remainder = trim(list(map(Fraction, numerator)))
    while remainder:
        dividend, next_divisor = divisor, remainder
        while len(dividend) >= len(next_divisor):
            shift = len(dividend) - len(next_divisor)
            factor = dividend[-1] / next_divisor[-1]
            for index, coefficient in enumerate(next_divisor):
                dividend[index + shift] -= factor * coefficient
            trim(dividend)
        divisor, remainder = next_divisor, dividend
    return len(denominator) - len(divisor)


def row_transfer(height):
    columns = tuple(product(COLOURS, repeat=height))
    canonical = [(column, pattern(column)) for column in columns]
    states = sorted({(pat, defects) for _, pat in canonical for defects in range(3)})
    index = {state: position for position, state in enumerate(states)}
    initial = [0] * len(states)
    matrix = [[0] * len(states) for _ in states]
    for _, pat in canonical:
        initial[index[pat, 0]] += 1
    for position, (old, defects) in enumerate(states):
        for new, pat in canonical:
            total = (defects + sum(left == right for left, right in zip(old, new))
                     + sum(left == right for left, right in zip(old[1:], new)))
            if total <= 2:
                matrix[position][index[pat, total]] += 1
    return states, initial, matrix


def evaluate(first_height, coefficients, state_data, exceptional_first=0):
    states, initial, matrix = state_data
    weights = [initial]
    for _ in range(first_height - 1):
        weights.append(advance(weights[-1], matrix))
    def combine(vectors):
        return [sum(coefficient * value for coefficient, value in zip(coefficients, row))
                for row in zip(*vectors)]
    residual = combine(weights[::-1])
    if any(residual):
        raise ArithmeticError(f'Recurrence residual: {residual}')
    prefix = []
    for step, vector in enumerate(weights):
        labelled = sum(weight for (_, defects), weight in zip(states, vector) if defects == 2)
        if step == 0:
            labelled += 3 * exceptional_first
        count, remainder = divmod(labelled, 6)
        if remainder:
            raise ArithmeticError('Labelled count not divisible by six')
        prefix.append(count)
    order = len(coefficients) - 1
    preceding = sum(a * b for a, b in zip(coefficients, prefix[-2::-1]))
    if first_height - order <= int(bool(exceptional_first)):
        raise ArithmeticError('Recurrence uses an exceptional initial term')
    return len(states), prefix, preceding


def check():
    for width, (first_height, coefficients) in SPECS.items():
        size, prefix, preceding = evaluate(first_height, coefficients, transfer(width), width == 3)
        if preceding != EXPECTED[width]:
            raise ArithmeticError('Unexpected preceding residual')
        series = [0, *prefix]
        numerator = [sum(coefficients[j] * series[i-j]
                         for j in range(min(i, len(coefficients) - 1) + 1))
                     for i in range(first_height)]
        order = reduced_denominator_degree(numerator, coefficients)
        if order != len(coefficients) - 1:
            raise ArithmeticError('Unexpected cancellation in the rational generating function')
        print(f'Width {width}: {size} coordinates; zero vector residual at height {first_height}; '
              f'preceding scalar residual {preceding}; reduced denominator degree {order}.')
        expected_numerator = {3: [0, 1, 25, -40, -108], 4: [0, 3, 164, -809, 1026],
                              5: [0, 12, 631, -8122, 30531, -52632, 37260, -11664]}
        if width in expected_numerator and numerator != expected_numerator[width]:
            raise ArithmeticError('Unexpected generating function numerator')
        if width == 5:
            if tuple(prefix) != WIDTH_FIVE_PREFIX:
                raise ArithmeticError('Unexpected width-five counts')
            print('Width-five canonical counts, heights 1 to 8:', ', '.join(map(str, prefix)))
    for height, (first_width, coefficients) in ROW_SPECS.items():
        size, _, preceding = evaluate(first_width, coefficients, row_transfer(height))
        if preceding != ROW_RESIDUALS[height]:
            raise ArithmeticError('Unexpected preceding residual')
        print(f'Height {height}: {size} coordinates; zero vector residual at width {first_width}; '
              f'preceding scalar residual {preceding}.')


if __name__ == '__main__':
    check()
