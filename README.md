# Digital Controller – Logic Specification

**Project:** Simulated Digital Controller  
**Internship:** VLSI Design Internship  
**Task:** Task 1 – Specify Logic  
**Project Type:** Digital Logic Design and Functional Specification

## 1. Project Overview

This project focuses on specifying the logic of a simulated digital controller using predefined binary input signals.

The controller evaluates four input signals – Reset, Enable, Input A and Input B – and generates a single-bit output based on the specified logical conditions.

The design is developed using the supplied synthetic practice dataset.

## 2. Project Objective

The objective is to define the functional behaviour of the digital controller, derive its Boolean expression, construct a complete truth table, and validate the expected output against the supplied practice data.

## 3. Input and Output Signals

- **reset:** Active-high reset input.
- **enable:** Controller enable input.
- **input_a:** First logical input.
- **input_b:** Second logical input.
- **output_y:** Single-bit controller output.

## 4. Boolean Function Derivation

The Boolean function was derived by examining the output combinations in the supplied practice dataset.

Only one input combination produces a HIGH output:

- Reset = 0
- Enable = 1
- Input A = 1
- Input B = 1

Using the canonical Sum of Minterms method, the function is represented as:

**Y = Σm(7)**

Expanding the corresponding minterm gives:

**Y = R' · E · A · B**

Since only one combination activates the output, this expression is already in its simplified form.

The resulting logic consists of an inversion of the reset signal followed by an AND operation involving the four required conditions.

## 5. Design Assumptions

- Reset is active-high.
- Reset has priority over other inputs.
- Enable is active-high.
- Both logical inputs must be HIGH to activate the output.
- The specified controller uses combinational logic.
- No clock frequency or propagation delay is assumed because these are not supplied.

## 6. Validation Approach

The supplied practice dataset contains 16 test records.

Validation covers:
- Normal operating conditions.
- Missing input conditions.
- Invalid non-binary input conditions.
- Reset priority behaviour.

Expected and observed outputs are compared to establish functional correctness.

## 7. Tools and Inputs

- GitHub – Project version control and documentation.
- CSV – Supplied practice dataset and validation records.
- Python – Data processing and validation.
- Verilog HDL – Planned for the subsequent implementation task.

Only supplied synthetic practice data and clearly labelled synthetic validation examples are used.

## 8. Scope and Limitations

This task covers logic specification and functional validation only. Verilog implementation, testbench simulation and timing analysis are reserved for their respective subsequent tasks.

This project is a simulated educational exercise and does not represent a physical hardware implementation.
