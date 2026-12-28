# Digital Controller – Design Assumptions

## 1. Signal assumptions

- All input signals are single-bit digital signals.
- Valid input values are 0 and 1.
- Reset is active-HIGH.
- Enable is active-HIGH.
- Output is a single-bit digital signal.

## 2. Reset behaviour

When reset is HIGH, the controller output is forced LOW regardless of the other input conditions.

## 3. Enable behaviour

The controller can generate an active output only when enable is HIGH.

## 4. Input conditions

Both input_a and input_b must be HIGH to generate an active output.

## 5. Clock assumptions

The supplied practice dataset does not contain a clock signal or define sequential behaviour. Therefore, the controller is specified as combinational logic.

If integrated into a clocked system later, inputs are assumed to be stable around the active rising clock edge for sampling.

## 6. Missing and invalid inputs

Missing input values will not be replaced with default values.

Values outside the binary domain {0,1} will be rejected during validation.

## 7. Design limitations

No clock frequency, propagation delay, setup time, hold time or physical hardware characteristics are specified at this stage.
