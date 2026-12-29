
module digital_controller_tb;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire output_y;

    digital_controller uut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .output_y(output_y)
    );

    initial begin
        $display("RESET ENABLE A B | OUTPUT");
        $monitor("  %b     %b    %b %b |   %b",
                 reset, enable, input_a, input_b, output_y);

        reset = 0; enable = 0; input_a = 0; input_b = 0;
        #10;

        reset = 0; enable = 1; input_a = 1; input_b = 1;
        #10;

        reset = 1; enable = 1; input_a = 1; input_b = 1;
        #10;

        $finish;
    end

endmodule
