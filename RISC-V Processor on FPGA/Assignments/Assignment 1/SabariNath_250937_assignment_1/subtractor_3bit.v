module subtractor_3bit (
    input  signed [2:0] a,
    input  signed [2:0] b,
    output signed [2:0] diff,
    output overflow
);
    wire [2:0] b_twos_comp;

    assign b_twos_comp = ~b + 3'b001;

    assign diff = a + b_twos_comp;

    assign overflow = (a[2] ^ b[2]) & (a[2] ^ diff[2]);

endmodule