`timescale 1ns / 1ps

module tb_subtractor_3bit;
    reg  signed [2:0] a;
    reg  signed [2:0] b;
    wire signed [2:0] diff;
    wire              overflow;

    
    subtractor_3bit uut (
        .a(a),
        .b(b),
        .diff(diff),
        .overflow(overflow)
    );

    initial begin
        
        $dumpfile("subtractor.vcd");
        $dumpvars(0, tb_subtractor_3bit);

        
        $monitor("Time=%0t | A=%0d (%b) | B=%0d (%b) | Diff=%0d (%b) | Overflow=%b",
                 $time, a, a, b, b, diff, diff, overflow);

        // Case 1: A > B
        a =  3; b =  1; #10;   //  3 - 1  =  2
        a =  1; b = -2; #10;   //  1 - (-2) =  3
        a = -1; b = -3; #10;   // -1 - (-3) =  2

        // Case 2: A = B
        a =  2; b =  2; #10;   //  2 - 2  =  0
        a = -2; b = -2; #10;   // -2 - (-2) =  0

        // Case 3: A < B
        a =  1; b =  3; #10;   //  1 - 3  = -2
        a = -3; b =  1; #10;   // -3 - 1  = -4
        a = -3; b = -1; #10;   // -3 - (-1) = -2

        // Bonus Case: Signed overflow (2 - (-2) = +4, outside [-4, +3])
        a =  2; b = -2; #10;

        $finish;
    end
endmodule