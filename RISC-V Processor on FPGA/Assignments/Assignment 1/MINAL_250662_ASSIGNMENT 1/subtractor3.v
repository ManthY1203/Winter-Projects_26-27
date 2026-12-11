// 3-bit signed subtractor using two's complement: A - B = A + (~B) + 1
// Inputs are sign-extended to 4 bits so the result (-7..+7) never overflows.
module subtractor3 (
    input  signed [2:0] A,
    input  signed [2:0] B,
    output signed [3:0] diff,   // 4-bit signed result
    output              gt,     // A > B
    output              eq,     // A == B
    output              lt      // A < B
);
    wire [3:0] a_ext = {A[2], A};          // sign extend
    wire [3:0] b_ext = {B[2], B};
    wire [3:0] b_neg = ~b_ext + 4'b0001;   // two's complement of B

    assign diff = a_ext + b_neg;           // A + (-B)

    assign lt = diff[3];                   // negative -> A < B
    assign eq = (diff == 4'b0000);
    assign gt = ~lt & ~eq;
endmodule
