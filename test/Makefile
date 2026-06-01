/*
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_axi_slave_receiver (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    reg [7:0] rx_data;
    reg       valid;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            rx_data <= 8'h00;
            valid   <= 1'b0;
        end
        else begin
            // ui_in = write data
            // uio_in[0] = write valid

            if (uio_in[0]) begin
                rx_data <= ui_in;
                valid   <= 1'b1;
            end
            else begin
                valid <= 1'b0;
            end
        end
    end

    assign uo_out  = rx_data;

    assign uio_out = {7'b0, valid};

    assign uio_oe  = 8'b00000001;

    wire _unused = &{ena, uio_in[7:1], 1'b0};

endmodule
