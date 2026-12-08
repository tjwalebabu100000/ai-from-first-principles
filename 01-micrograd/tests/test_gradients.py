from engine import Value


def test_addition_gradients():

    a = Value(2.0)
    b = Value(3.0)

    c = a + b

    c.grad = 1.0
    c._backward()

    assert a.grad == 1.0
    assert b.grad == 1.0
    

def test_multiplication_gradients():

    a = Value(2.0)
    b = Value(3.0)

    c = a * b

    c.grad = 1.0
    c._backward()

    assert a.grad == 3.0
    assert b.grad == 2.0
    

def test_negative_multiplication_gradients():

    a = Value(-2.0)
    b = Value(3.0)

    c = a * b

    c.grad = 1.0
    c._backward()

    assert a.grad == 3.0
    assert b.grad == -2.0    
    
    
def test_multiplication_by_zero_gradients():

    a = Value(5.0)
    b = Value(0.0)

    c = a * b

    c.grad = 1.0
    c._backward()

    assert a.grad == 0.0
    assert b.grad == 5.0    
    
    
def test_multiplication_repeated_variables_gradients():

    a = Value(3.0)

    c = a * a

    c.grad = 1.0
    c._backward()

    assert a.grad == 6.0   
    
    
def test_multiplication_upstream_gradient_gradients():

    a = Value(2.0)
    b = Value(3.0)

    c = a * b

    c.grad = 4.0
    c._backward()

    assert a.grad == 12.0
    assert b.grad == 8.0        