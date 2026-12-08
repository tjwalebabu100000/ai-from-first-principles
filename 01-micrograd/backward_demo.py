from engine import Value

a = Value(2.0)
b = Value(-3.0)
c = Value(10.0)
f = Value(-2.0)

e = a * b
d = e + c
L = d * f

# Seed the final gradient
L.grad = 1.0

# Execute backward operations manually
L._backward()
d._backward()
e._backward()

for name, node in [
    ("a", a),
    ("b", b),
    ("c", c),
    ("d", d),
    ("e", e),
    ("f", f),
    ("L", L)
]:
    print(name, "data:", node.data, "grad:", node.grad)
    
# from engine import Value

# a = Value(2.0)
# b = Value(3.0)

# c = a + b

# c.grad = 1.0

# c._backward()

# print("a:", a.data, "gradient:", a.grad)
# print("b:", b.data, "gradient:", b.grad)
# print("c:", c.data, "gradient:", c.grad)

# from engine import Value

# a = Value(2.0)
# b = Value(3.0)

# c = a * b

# c.grad = 1.0

# c._backward()

# print("a gradient:", a.grad)
# print("b gradient:", b.grad)