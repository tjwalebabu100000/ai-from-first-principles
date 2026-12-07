from engine import Value


def test_addition():
    a = Value(2.0)
    b = Value(3.0)

    result = a + b

    assert result.data == 5.0


def test_multiplication():
    a = Value(2.0)
    b = Value(-3.0)

    result = a * b

    assert result.data == -6.0
    
    
def test_negative_numbers():
    a = Value(-5.0)
    b = Value(-3.0)

    result = a + b

    assert result.data == -8.0    
    

def test_multiplication_by_zero():
    a = Value(7.0)
    b = Value(0.0)

    result = a * b

    assert result.data == 0.0
    
    
def test_chained_operations():
    a = Value(2.0)
    b = Value(-3.0)
    c = Value(10.0)
    f = Value(-2.0)

    e = a * b
    d = e + c
    L = d * f

    assert e.data == -6.0
    assert d.data == 4.0
    assert L.data == -8.0
    
    
def test_parent_node_tracking():
    a = Value(2.0)
    b = Value(3.0)

    result = a + b

    assert a in result._prev
    assert b in result._prev
    assert len(result._prev) == 2
    
    
def test_operation_tracking():
    a = Value(2.0)
    b = Value(3.0)

    addition_result = a + b
    multiplication_result = a * b

    assert addition_result._op == "+"
    assert multiplication_result._op == "*"                