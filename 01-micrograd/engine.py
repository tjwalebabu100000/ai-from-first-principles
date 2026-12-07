class Value:

    def __init__(self, data, _children=(), _op=""):
        self.data = data
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _op

    def __repr__(self):
        return f"Value(data={self.data})"

    def __add__(self, other):
        # Implement addition
        out = Value(self.data + other.data, (self,other), "+")
        return out

    def __mul__(self, other):
        # Implement multiplication
        out = Value(self.data * other.data, (self,other), "*")
        return out
    

a = Value(2.0)
b = Value(-3.0)
c = Value(10.0)
f = Value(-2.0)

e = a * b
d = e + c
L = d * f

print(e)
print(d)
print(L)


print(e._op)
print(e._prev)    