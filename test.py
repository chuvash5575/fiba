def fibonacci(n):
  a, b = 0, 1
  result = []
  for _ in range(n):
    result.append(a)
    a, b = b, a + b
  return result


# Выведет первые 10 чисел: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
print(fibonacci(10))

