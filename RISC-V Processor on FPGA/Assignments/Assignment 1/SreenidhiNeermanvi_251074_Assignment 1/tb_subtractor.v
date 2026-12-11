`timescale 1ns/1ps

module tb_subtractor;
reg signed [2:0] A ;
reg signed [2:0] B ;
wire signed[3:0] diff;
subtractor s(.A(A),.B(B),.diff(diff));
initial begin
    $dumpfile("subtractor.vcd");
    $dumpvars(0,tb_subtractor);
    A=3'sd3;
    B=3'sd1;
    #10;
    A=3'sd2;
    B=3'sd2;
    #10;
    A=-3'sd2;
    B=3'sd1;
    #10;
    $finish;

end
initial begin
    $monitor("Time=%0t | A=%0d | B=%0d | Difference=%0d",$time,A,B,diff);
end
endmodule

