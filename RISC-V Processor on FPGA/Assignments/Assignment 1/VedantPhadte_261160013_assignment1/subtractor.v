
module subtractor (
    input  signed [2:0] A,
    input  signed [2:0] B,
    output signed [3:0] Y
);

    // Extend both operands to 4 bits
    wire signed [3:0] A_ext;
    wire signed [3:0] B_ext;

    assign A_ext = {A[2], A};
    assign B_ext = {B[2], B};

    // Two's complement subtraction
    assign Y = A_ext + (~B_ext) + 4'b0001;

endmodule

