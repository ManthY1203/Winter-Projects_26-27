module full_addr_1b(
    input a,
    input b,
    input cin,
    output out,
    output cout
);
    assign out  = a ^ b ^ cin;
    assign cout = (a & b) | (cin & (a ^ b));
endmodule

module full_addr_3b(sum3, carry, a3, b3);
    input [2:0] a3, b3;
    output [2:0] sum3;
    output carry;
    wire [1:0] internal_c;
    full_addr_1b A0 (a3[0], b3[0], 1'b0, sum3[0], internal_c[0]);
    full_addr_1b A1 (a3[1], b3[1], internal_c[0], sum3[1], internal_c[1]);
    full_addr_1b A2 (a3[2], b3[2], internal_c[1], sum3[2], carry);
endmodule

module neg(a,b);
    input [2:0] a;
    output [2:0] b;
    wire [2:0] ones;
    wire [2:0] int_c;
    assign ones=~a;
    full_addr_1b B0 (ones[0], 1'b1, 1'b0, b[0], int_c[0]);
    full_addr_1b B1 (ones[1], 1'b0, int_c[0], b[1], int_c[1]);
    full_addr_1b B2 (ones[2], 1'b0, int_c[1], b[2], int_c[2]);
endmodule

module subs (a,b,overflow,sub);
    input [2:0] a, b;
    output [2:0] sub;
    output overflow;
    wire [2:0] negation;
    neg C0 (b,negation);
    wire cout;
    full_addr_3b c1 (sub,cout,a,negation);
    assign overflow= (a[2]^b[2])&(sub[2]^a[2]);
endmodule
    