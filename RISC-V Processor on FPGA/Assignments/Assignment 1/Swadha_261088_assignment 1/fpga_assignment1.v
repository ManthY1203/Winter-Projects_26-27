module subtractor(a,b,out);

    input [2:0]a;
    input [2:0]b;
    output [3:0]out;

    wire [3:0]x;
    assign x = (~{b[2] , b}) + 4'b0001;

    assign out = {a[2] , a} + x;

endmodule

