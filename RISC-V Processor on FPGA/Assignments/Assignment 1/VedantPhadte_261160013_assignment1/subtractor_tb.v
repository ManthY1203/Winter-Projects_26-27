
`timescale 1ns/1ps

module subtractor_tb;

    reg signed [2:0] A;
    reg signed [2:0] B;

    wire signed [3:0] Y;

    // Instantiate the subtractor
    subtractor uut (
        .A(A),
        .B(B),
        .Y(Y)
    );

    initial begin

        $dumpfile("subtractor.vcd");
        $dumpvars(0, subtractor_tb);

        $display("Time\tA\tB\tY");

        // Test Case 1: A > B
        A = 3'b011;   // +3
        B = 3'b001;   // +1
        #10;
        $display("%0t\t%0d\t%0d\t%0d",
                  $time, A, B, Y);

        // Test Case 2: A = B
        A = 3'b010;   // +2
        B = 3'b010;   // +2
        #10;
        $display("%0t\t%0d\t%0d\t%0d",
                  $time, A, B, Y);

        // Test Case 3: A < B
        A = 3'b001;   // +1
        B = 3'b011;   // +3
        #10;
        $display("%0t\t%0d\t%0d\t%0d",
                  $time, A, B, Y);

        // Additional signed test case
        A = 3'b101;   // -3
        B = 3'b010;   // +2
        #10;
        $display("%0t\t%0d\t%0d\t%0d",
                  $time, A, B, Y);

        // Additional signed test case
        A = 3'b011;   // +3
        B = 3'b100;   // -4
        #10;
        $display("%0t\t%0d\t%0d\t%0d",
                  $time, A, B, Y);

        #10;
        $finish;

    end

endmodule
