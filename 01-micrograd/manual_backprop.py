def compute_loss(a, b, c, f):
    e = a * b
    d = e + c
    L = d * f

    return L


a = 2.0
b = -3.0
c = 10.0
f = -2.0

h = 1e-5

L = compute_loss(a, b, c, f)

# Numerical gradient with respect to a
L_perturbed = compute_loss(a + h, b, c, f)

grad_a = (L_perturbed - L) / h

# Numerical gradient with respect to b
L_perturbed_b = compute_loss(a , b + h, c, f)
grad_b = (L_perturbed_b - L) / h

# Numerical gradient with respect to c
L_perturbed_c = compute_loss(a , b, c + h, f)
grad_c = (L_perturbed_c - L) / h

# Numerical gradient with respect to f
L_perturbed_f = compute_loss(a, b, c, f + h)
grad_f = (L_perturbed_f - L) / h

print("Gradient of a:", grad_a)
print("Gradient of b:", grad_b)
print("Gradient of c:", grad_c)
print("Gradient of f:", grad_f)