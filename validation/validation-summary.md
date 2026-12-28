# Functional Validation Summary

## 1. Purpose

The purpose of validation is to verify that the specified digital controller follows the defined Boolean logic and correctly handles invalid input conditions.

## 2. Validation method

The controller specification was evaluated using the supplied synthetic practice records and additional clearly labelled synthetic validation cases.

The Boolean function used for evaluation is:

Y = R' · E · A · B

## 3. Test scenarios

### Test 1 – Normal operating condition

All required conditions are satisfied.

Expected output: 1

Observed output: 1

Result: PASS

### Test 2 – Missing input

Input A is missing.

Expected behaviour: Reject the incomplete input and do not generate a fabricated binary output.

Observed behaviour: Missing input detected.

Result: PASS

### Test 3 – Constraint violation

Input A is assigned the value 2, which is outside the allowed binary domain.

Expected behaviour: Reject the invalid input.

Observed behaviour: Non-binary value detected.

Result: PASS

### Test 4 – Reset priority

Reset is HIGH while all other inputs are HIGH.

Expected output: 0

Observed output: 0

Result: PASS

## 4. Validation conclusion

The four validation scenarios satisfy the documented logic and input constraints.

The supplied practice dataset contains 16 records, and the specified logic produces outputs matching all 16 supplied expected outputs.

The missing-input and non-binary cases are additional synthetic validation scenarios.

This validation establishes functional agreement with the supplied data. It is not a substitute for HDL simulation, which is covered in Task 3.
