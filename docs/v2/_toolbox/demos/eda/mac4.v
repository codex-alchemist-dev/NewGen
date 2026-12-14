// Tiny demo block: four 8x8 multiply-accumulate lanes with a 24-bit accumulator each.
module mac4 (input clk, input rst, input en,
             input [31:0] a, input [31:0] b, output [95:0] acc);
  genvar i;
  generate for (i = 0; i < 4; i = i + 1) begin : lane
    reg [23:0] r;
    always @(posedge clk) if (rst) r <= 0; else if (en) r <= r + a[i*8+:8] * b[i*8+:8];
    assign acc[i*24+:24] = r;
  end endgenerate
endmodule
