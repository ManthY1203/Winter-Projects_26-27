module tb_sub;
    reg signed [2:0] a3, b3;
    wire signed [2:0] sub3;
    wire overflow;

    subs test (a3,b3,overflow,sub3);
    initial begin
        $dumpfile("sub.vcd");
        $dumpvars(0,tb_sub);
        $monitor("t=%0t | a=%b (%0d)  b=%b (%0d) | sub=%b (%0d)  ovf=%b",$time, a3, a3, b3, b3, sub3, sub3, overflow);

        // --- Case 1: A = B (expected sub = 000 (0), ovf = 0) ---
        a3 = 3'b000; b3 = 3'b000; #5;  //  0 -  0 =  0
        a3 = 3'b010; b3 = 3'b010; #5;  // +2 - +2 =  0
        a3 = 3'b110; b3 = 3'b110; #5;  // -2 - -2 =  0
        a3 = 3'b100; b3 = 3'b100; #5;  // -4 - -4 =  0

        // --- Case 2: A > B, no overflow (expected sub > 0, ovf = 0) ---
        a3 = 3'b011; b3 = 3'b001; #5;  // +3 - +1 = +2 (010)
        a3 = 3'b010; b3 = 3'b111; #5;  // +2 - -1 = +3 (011)
        a3 = 3'b111; b3 = 3'b101; #5;  // -1 - -3 = +2 (010)
        a3 = 3'b101; b3 = 3'b100; #5;  // -3 - -4 = +1 (001)

        // --- Case 3: A < B, no overflow (expected sub < 0, ovf = 0) ---
        a3 = 3'b001; b3 = 3'b011; #5;  // +1 - +3 = -2 (110)
        a3 = 3'b000; b3 = 3'b011; #5;  //  0 - +3 = -3 (101)
        a3 = 3'b110; b3 = 3'b001; #5;  // -2 - +1 = -3 (101)
        a3 = 3'b111; b3 = 3'b011; #5;  // -1 - +3 = -4 (100)
        a3 = 3'b100; b3 = 3'b111; #5;  // -4 - -1 = -3 (101)

        // --- Case 4: Overflow edge cases (expected ovf = 1) ---
        a3 = 3'b011; b3 = 3'b111; #5;  // A > B: +3 - -1 = +4 -> wraps to -4 (100), ovf = 1
        a3 = 3'b000; b3 = 3'b100; #5;  // A > B:  0 - -4 = +4 -> wraps to -4 (100), ovf = 1
        a3 = 3'b100; b3 = 3'b001; #5;  // A < B: -4 - +1 = -5 -> wraps to +3 (011), ovf = 1
        a3 = 3'b101; b3 = 3'b010; #5;  // A < B: -3 - +2 = -5 -> wraps to +3 (011), ovf = 1
        $finish;
    end
endmodule
