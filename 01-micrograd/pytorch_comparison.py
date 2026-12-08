import torch

a = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(-3.0, requires_grad=True)
c = torch.tensor(10.0, requires_grad=True)
f = torch.tensor(-2.0, requires_grad=True)

e = a * b
d = e + c
L = d * f

L.backward()

print("a gradient:", a.grad.item())
print("b gradient:", b.grad.item())
print("c gradient:", c.grad.item())
print("f gradient:", f.grad.item())