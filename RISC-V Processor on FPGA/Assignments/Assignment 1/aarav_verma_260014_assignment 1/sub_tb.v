module sub_tb;
    reg signed [2:0] a;
    reg signed [2:0] b;
    wire signed [2:0] diff;
    wire overflow;
    integer fail;

    sub3 dut (a, b, diff, overflow);

    task check;
        input reg signed [2:0] in_a, in_b;
        input signed [2:0] exp;
        input exp_overflow;
        begin
            a = in_a;
            b = in_b;
            #1;
            if(exp != diff || overflow != exp_overflow) begin
                $display("FAIL: a=%d b=%d | diff=%d exp=%d | overflow=%b exp=%b", a, b, diff, exp, overflow, exp_overflow);
                fail = fail + 1;
            end
        end
    endtask

    initial begin
        $dumpfile("result.vcd");
        $dumpvars(0, sub_tb);
        fail = 0;

        for (integer i = 3; i >= -4; i = i - 1)
            for (integer j = 3; j >= -4; j = j - 1)
                check(i, j, i - j, (i - j > 3) || (i - j < -4));
            
        if (fail == 0)
            $display("PASSED ALL CASES");
        else
            $display("FAILED %d CASES", fail);

        $finish;
    end
endmodule