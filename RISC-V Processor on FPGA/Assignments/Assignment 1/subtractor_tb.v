module subtractor_tb();
  reg signed [2:0] A, B;
  wire signed [3:0] result;

  _3bit_signed_subtractor uut(.A(A), .B(B), .result(result));
  
  initial begin 

    $dumpfile("subtractor.vcd");
    $dumpvars(0, subtractor_tb);
    
    // A = B 
    A = 3'sd0;  B = 3'sd0;  #10; //  0 -  0 =  0
    A = -3'sd2; B = -3'sd2; #10; // -2 - (-2) = 0

    //A > B
    A = 3'sd3;  B = 3'sd1;  #10; //  3 -  1 = +2 
    A = 3'sd2;  B = -3'sd3; #10; //  2 - (-3) = +5
    A = 3'sd3;  B = -3'sd4; #10; //  3 - (-4) = +7 
    A = -3'sd1; B = -3'sd3; #10; // -1 - (-3) = +2 

    //A < B 
    A = 3'sd1;  B = 3'sd3;  #10; //  1 -  3 = -2 
    A = -3'sd2; B = 3'sd2;  #10; // -2 -  2 = -4 
    A = -3'sd4; B = 3'sd3;  #10; // -4 -  3 = -7 
    A = -3'sd3; B = -3'sd1; #10; // -3 - (-1) = -2 
  
    $finish;
  end

endmodule