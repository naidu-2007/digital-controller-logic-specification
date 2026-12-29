
def validate_inputs(data):
    required = ["reset", "enable", "input_a", "input_b"]

    # Check for missing inputs
    for field in required:
        if field not in data or data[field] is None:
            return f"REJECTED: Missing input - {field}"

    # Check that every input is binary
    for field in required:
        if data[field] not in (0, 1):
            return f"REJECTED: Invalid value for {field}"

    return "ACCEPTED: All inputs are valid"


# Test 1: Normal input
test1 = {
    "reset": 0,
    "enable": 1,
    "input_a": 1,
    "input_b": 1
}

# Test 2: Missing input
test2 = {
    "reset": 0,
    "enable": 1,
    "input_b": 1
}

# Test 3: Constraint violation
test3 = {
    "reset": 0,
    "enable": 1,
    "input_a": 2,
    "input_b": 1
}

print("Test 1:", validate_inputs(test1))
print("Test 2:", validate_inputs(test2))
print("Test 3:", validate_inputs(test3))
