module add1 (
    input a,
    input b,
    input cin,
    output sum,
    output cout );

    assign sum = a^b^cin;
    assign cout = a&b | b&cin | cin&a;
endmodule

module add3 (
    input [2:0] a,
    input [2:0] b,
    input cin,
    output [2:0] sum,
    output cout );

    wire cx, cy;
    
    add1 a0 (a[0], b[0], cin, sum[0], cx);
    add1 a1 (a[1], b[1], cx, sum[1], cy);
    add1 a2 (a[2], b[2], cy, sum[2], cout);
endmodule

module sub3 (
    input signed [2:0] a,
    input signed [2:0] b,
    output signed [2:0] diff,
    output overflow );

    wire x;
    add3 A (a, ~b, 1'b1, diff, x);
    assign overflow = (a[2] ^ b[2]) & (a[2] ^ diff[2]);
endmodule
