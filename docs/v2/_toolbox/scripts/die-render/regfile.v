// 64 x 32-bit, 2 read / 1 write register file (cache/register-array stand-in)
module regfile (input clk, input we, input [5:0] wa, input [31:0] wd,
                input [5:0] ra0, input [5:0] ra1, output reg [31:0] rd0, output reg [31:0] rd1);
  reg [31:0] mem [0:63];
  always @(posedge clk) begin
    if (we) mem[wa] <= wd;
    rd0 <= mem[ra0]; rd1 <= mem[ra1];
  end
endmodule
