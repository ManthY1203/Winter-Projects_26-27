`timescale 1ns/1ps
module testbench;

    reg signed [2:0] A, B;
    wire signed [3:0] Y;
    subtractor sub(A,B,Y);

    initial begin
        $dumpfile("subtractor.vcd");
        $dumpvars(0, testbench);

        $monitor("Time=%0t A=%d B=%d Y=%d", $time, A, B, Y);

        // Case 1: A > B
        A = 3'sd3; B = 3'sd1;
        #10;

        // Case 2: A = B
        A = 3'sd2; B = 3'sd2;
        #10;

        // Case 3: A < B
        A = -3'sd2; B = 3'sd1;
        #10;

        $finish;
    end

endmodule