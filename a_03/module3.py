import logic_gate as lg

x1 = 1
x2 = 1

logic_gate = lg.LogicGate()

logic_gate.or_gate(x1, x2)
logic_gate.print_output("OR")

logic_gate.and_gate(x1, x2)
logic_gate.print_output("AND")

logic_gate.nand_gate(x1, x2)
logic_gate.print_output("NAND")

logic_gate.nor_gate(x1, x2)
logic_gate.print_output("NOR")

logic_gate.xor_gate(x1, x2)
logic_gate.print_output("XOR")

x1 = 1
x2 = 0

logic_gate = lg.LogicGate()

logic_gate.or_gate(x1, x2)
logic_gate.print_output("OR")

logic_gate.and_gate(x1, x2)
logic_gate.print_output("AND")

logic_gate.nand_gate(x1, x2)
logic_gate.print_output("NAND")

logic_gate.nor_gate(x1, x2)
logic_gate.print_output("NOR")

logic_gate.xor_gate(x1, x2)
logic_gate.print_output("XOR")