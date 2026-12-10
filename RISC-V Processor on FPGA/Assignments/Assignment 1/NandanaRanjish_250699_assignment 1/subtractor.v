module _3bit_signed_subtractor (
    input wire signed [2:0] A, B, output wire signed [3:0] result
);
 assign result = (A==B) ? 0:
                 (A>B) ? (A+~B+1) :~(~A+B+1)+1;

endmodule 