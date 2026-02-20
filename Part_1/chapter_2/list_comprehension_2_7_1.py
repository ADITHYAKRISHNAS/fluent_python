lax_coordinates = (33.9425, -118.408056)
latitude, longitude = lax_coordinates #unpacking
print(latitude)
print(longitude)


a, b, *rest = range(5)
print(a, b, rest)
a, b, *rest = range(3)
print(a, b, rest)
a, b, *rest = range(2)
print(a, b, rest)

a, *body, c, d = range(5)
print(a, body, c, d)

*head, b, c, d = range(5)
print(head, b, c, d)

def fun(a,b,c, d, *rest):
    return a, b, c, d, rest

print(fun(*[1,2], 3, *range(4, 7)))