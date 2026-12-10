# 3-Bit Signed Subtractor (Two's Complement)

Verilog design and testbench for a 3-bit signed subtractor (`A - B`) using two's complement arithmetic (`A + (~B + 1)`), with signed overflow detection.

## Files

- `sub3.v` — RTL modules:
  - `full_addr_1b`: 1-bit full adder
  - `full_addr_3b`: 3-bit ripple-carry adder
  - `neg`: 3-bit two's complement negator (`~a + 1`)
  - `subs`: 3-bit signed subtractor (`a - b`) with `overflow` flag
- `tb_subs.v` — Testbench (`tb_sub`) covering `A = B`, `A > B`, `A < B`, and signed overflow boundary cases, dumping waveforms to `sub.vcd`.

## How to Run

From inside the `Assignment1` directory:

1. **Compile the design and testbench:**
   ```bash
   iverilog -o tb_subs.vvp tb_subs.v sub3.v
   ```

2. **Run the simulation (prints `$monitor` results and generates `sub.vcd`):**
   ```bash
   vvp tb_subs.vvp
   ```

3. **View waveforms in GTKWave:**
   ```bash
   gtkwave sub.vcd
   ```

   
