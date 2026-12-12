module tb_subtractor;
    reg [2:0] a;
    reg [2:0] b;
    wire [3:0] out;

    subtractor test (a, b, out);
    initial begin
        $dumpfile("fpga_assignment1.vcd");
        $dumpvars(0,tb_subtractor);
        a = 3'b000; b = 3'b000;   
        #5;
        a = 3'b001; b = 3'b001; 
        #5;
        a = 3'b011; b = 3'b101;  
        #5;
        a = 3'b111; b = 3'b001;   
        #5;
        a = 3'b001; b = 3'b100;   
        #5;
        a = 3'b010; b = 3'b101;   
        #5;
        a = 3'b111; b = 3'b001;
        #5;
        a = 3'b111; b = 3'b111;   
        #5;
        $finish;
    end
endmodule
