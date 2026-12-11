module subtractor(input signed [2:0] A,input signed [2:0] B,output signed [3:0] Y);

    wire signed [3:0] Aext;
    wire signed [3:0] Bext;
    assign Aext = {A[2], A};
    assign Bext = {B[2], B}; 
    assign Y = Aext + (~Bext) + 4'b0001;

endmodule


