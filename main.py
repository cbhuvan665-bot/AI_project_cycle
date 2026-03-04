import math

# -----------------------------
# Statistical Functions
# -----------------------------

def mean(data):
    return sum(data) / len(data)


def median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]


def variance(data):
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / len(data)


def standard_deviation(data):
    return math.sqrt(variance(data))


def covariance(x, y):
    mean_x = mean(x)
    mean_y = mean(y)
    return sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y)) / len(x)


def correlation(x, y):
    return covariance(x, y) / (standard_deviation(x) * standard_deviation(y))


def min_value(data):
    return min(data)


def max_value(data):
    return max(data)


def range_value(data):
    return max(data) - min(data)


def normalize(data):
    min_val = min_value(data)
    max_val = max_value(data)
    return [(x - min_val) / (max_val - min_val) for x in data]


# -----------------------------
# Linear Algebra Functions
# -----------------------------

def dot_product(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))


def vector_magnitude(v):
    return math.sqrt(sum(x ** 2 for x in v))


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def matrix_addition(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def matrix_multiplication(A, B):
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]

    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]

    return result


# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    x = [1, 2, 3]
    y = [4, 5, 6]

    print("Mean:", mean(data))
    print("Median:", median(data))
    print("Variance:", variance(data))
    print("Standard Deviation:", standard_deviation(data))
    print("Correlation:", correlation(x, y))
    print("Dot Product:", dot_product(x, y))