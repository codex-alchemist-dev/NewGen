// 16-lane 8x8 multiply-accumulate array (shader/matrix-lane stand-in)
module mac16 (input clk, input rst, input en, input [127:0] a, input [127:0] b, output [383:0] acc);
  genvar i;
  generate for (i = 0; i < 16; i = i + 1) begin : lane
    reg [23:0] r; reg [7:0] ra, rb;
    always @(posedge clk) begin ra <= a[i*8+:8]; rb <= b[i*8+:8]; if (rst) r <= 0; else if (en) r <= r + ra * rb; end
    assign acc[i*24+:24] = r;
  end endgenerate
endmodule
