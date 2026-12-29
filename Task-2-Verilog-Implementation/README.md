# Task 2 – Verilog Implementation

## 1. Project Overview

**Project:** Digital Controller (Simulated)  
**Internship:** Swynex VLSI Design Internship  
**Task:** Task 2 – Write Verilog

The objective of this task is to implement the digital controller logic specified in Task 1 using synthesizable Verilog HDL.

## 2. Design Objective

The controller generates an output based on four 1-bit inputs:

- `reset`
- `enable`
- `input_a`
- `input_b`

The output becomes HIGH only when reset is LOW and all remaining inputs are HIGH.

## 3. Boolean Logic Equation

`output_y = (~reset) & enable & input_a & input_b`

## 4. RTL Implementation

The synthesizable Verilog module is available in:

`rtl/digital_controller.v`

The design uses continuous assignment and combinational logic. No clock or sequential storage elements are used.

## 5. Simulation

**Tool:** EDA Playground  
**Simulator:** Icarus Verilog 12.0

The design was tested using a Verilog testbench.

Three simulation conditions were checked:

| Test | Input condition | Expected output | Observed output |
|---|---|---:|---:|
| 1 | Reset=0, Enable=0, A=0, B=0 | 0 | 0 |
| 2 | Reset=0, Enable=1, A=1, B=1 | 1 | 1 |
| 3 | Reset=1, Enable=1, A=1, B=1 | 0 | 0 |

All three observed outputs matched the expected outputs.

## 6. Input Validation

A Python input-validation script was used to check input data before it is supplied to the 1-bit Verilog module.

| Test | Condition | Result |
|---|---|---|
| T01 | Normal binary inputs | Accepted |
| T02 | Missing input_a | Rejected |
| T03 | input_a = 2 | Rejected |

All three input-validation checks produced the expected results.

## 7. Tools Used

- Verilog HDL
- EDA Playground
- Icarus Verilog 12.0
- Python
- GitHub

## 8. Assumptions

- All controller inputs are 1-bit binary signals.
- Reset is active-high.
- Reset has priority over enable and data inputs.
- The design is combinational because no clock or state information was specified.
- Missing and out-of-range input values are rejected by the Python validation stage before reaching the RTL module.

## 9. Limitations

- The module does not include clocked or sequential behavior.
- The RTL module does not itself detect missing CSV fields or numeric values outside the binary range.
- The simulation covers selected test conditions rather than every possible input combination.

## 10. Repository Structure

- `rtl/` – Verilog source code
- `simulation/` – Testbench and simulation evidence
- `validation/` – Python input validation and validation results

## 11. Conclusion

The digital controller was implemented using synthesizable Verilog. The simulation produced the expected outputs for the three tested conditions, and the Python validation script correctly accepted valid inputs and rejected missing or invalid inputs.
