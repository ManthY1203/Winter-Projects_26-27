module testbench;

reg signed [2:0] A, B;
wire signed [3:0] out;

signed_subtractor uut (A,B,out);

initial begin 

	$dumpfile("wave.vcd");
	$dumpvars(0,testbench);

	$monitor("A = %b(%d), B = %b(%d), A-B = %b(%d)", A, A, B, B, out, out);
	A = 3'b011;B = 3'b001;
	#10;
	A = 3'b101; B = 3'b101;
	#10;
	A = 3'b110; B = 3'b000;
	#10;
	A = 3'b100; B = 3'b011;
	#10;
	A = 3'b011; B = 3'b100;
	#10;
	A = 3'b110; B = 3'b101;
	#10;
	A = 3'b101; B = 3'b110;
	#10;
	A = 3'b000; B = 3'b100;
	#10;
	
	$display("Test Complete");

	$finish;
end

endmodule
