module signed_subtractor (
	input signed [2:0] A, B,
	output signed [3:0] out
);

	assign out = A-B;
	
endmodule

