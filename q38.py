x = 10  # Global variable

def test_scope():
    x = 20  # Local variable
    print("Local x inside function:", x)

test_scope()
print("Global x outside function:", x)