`default_nettype none

module tt_um_axi_slave_receiver (
    input  wire        clk,
    input  wire        rst_n,

    // AXI Write Address Channel
    input  wire [31:0] s_axi_awaddr,
    input  wire        s_axi_awvalid,
    output reg         s_axi_awready,

    // AXI Write Data Channel
    input  wire [31:0] s_axi_wdata,
    input  wire [3:0]  s_axi_wstrb,
    input  wire        s_axi_wvalid,
    output reg         s_axi_wready,

    // AXI Write Response Channel
    output reg [1:0]   s_axi_bresp,
    output reg         s_axi_bvalid,
    input  wire        s_axi_bready,

    // Output Register
    output reg [31:0]  rx_data
);

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        s_axi_awready <= 0;
        s_axi_wready  <= 0;
        s_axi_bvalid  <= 0;
        s_axi_bresp   <= 2'b00;
        rx_data       <= 32'd0;
    end
    else begin

        s_axi_awready <= 1'b1;
        s_axi_wready  <= 1'b1;

        if (s_axi_awvalid && s_axi_wvalid) begin
            rx_data <= s_axi_wdata;

            s_axi_bvalid <= 1'b1;
            s_axi_bresp  <= 2'b00; // OKAY
        end

        if (s_axi_bvalid && s_axi_bready) begin
            s_axi_bvalid <= 1'b0;
        end
    end
end

endmodule
