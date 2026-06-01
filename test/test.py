# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting AXI Slave Receiver Test")

    # Clock: 100 KHz
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 10)

    dut.rst_n.value = 1

    await ClockCycles(dut.clk, 1)

    # Test Case 1
    dut._log.info("Write Data = 0x55")

    dut.ui_in.value = 0x55
    dut.uio_in.value = 0x01   # valid = 1

    await ClockCycles(dut.clk, 1)

    assert dut.uo_out.value == 0x55, \
        f"Expected 0x55, Got {int(dut.uo_out.value)}"

    assert dut.uio_out.value == 0x01, \
        f"Expected valid=1, Got {int(dut.uio_out.value)}"

    # Test Case 2
    dut._log.info("Write Data = 0xAA")

    dut.ui_in.value = 0xAA
    dut.uio_in.value = 0x01

    await ClockCycles(dut.clk, 1)

    assert dut.uo_out.value == 0xAA, \
        f"Expected 0xAA, Got {int(dut.uo_out.value)}"

    # Test Case 3
    dut._log.info("Valid Low")

    dut.uio_in.value = 0x00

    await ClockCycles(dut.clk, 1)

    assert dut.uio_out.value == 0x00, \
        f"Expected valid=0, Got {int(dut.uio_out.value)}"

    dut._log.info("AXI Slave Receiver Test Passed")
