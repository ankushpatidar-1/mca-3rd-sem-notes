def valid_triangle(a, b, c):
    return (a > 0 and b > 0 and c > 0
            and a + b > c
            and a + c > b
            and b + c > a)

if valid_triangle(3, 4, 5):
    print("Triangle is possible")
else:
    print("Triangle is not possible")
