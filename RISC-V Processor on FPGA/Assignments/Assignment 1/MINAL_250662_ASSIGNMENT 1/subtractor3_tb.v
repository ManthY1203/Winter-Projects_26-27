`timescale 1ns/1ps
module subtractor3_tb;
    reg  signed [2:0] A, B;
    wire signed [3:0] diff;
    wire gt, eq, lt;

    subtractor3 uut (.A(A), .B(B), .diff(diff), .gt(gt), .eq(eq), .lt(lt));

    integer errors = 0;

    task check(input signed [2:0] a, input signed [2:0] b);
        begin
            A = a; B = b; #10;
            if (diff !== (a - b)) begin
                $display("FAIL: %0d - %0d = %0d (expected %0d)", a, b, diff, a-b);
                errors = errors + 1;
            end else
                $display("PASS: %0d - %0d = %0d  gt=%b eq=%b lt=%b", a, b, diff, gt, eq, lt);
        end
    endtask

    initial begin
        $dumpfile("subtractor3.vcd");
        $dumpvars(0, subtractor3_tb);

        // A > B
        check( 3'sd3,  3'sd1);
        check( 3'sd2, -3'sd2);
        check( 3'sd3, -3'sd4);   // max positive result (+7)
        // A = B
        check( 3'sd2,  3'sd2);
        check(-3'sd3, -3'sd3);
        check( 3'sd0,  3'sd0);
        // A < B
        check( 3'sd1,  3'sd3);
        check(-3'sd2,  3'sd2);
        check(-3'sd4,  3'sd3);   // min negative result (-7)

        if (errors == 0) $display("All tests passed.");
        else             $display("%0d test(s) failed.", errors);
        #10 $finish;
    end
endmodule
