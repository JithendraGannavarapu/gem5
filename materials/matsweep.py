from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.no_cache import NoCache
from gem5.components.memory.single_channel import SingleChannelDDR3_1600
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.components.processors.cpu_types import CPUTypes
from gem5.resources.resource import CustomResource
from gem5.simulate.simulator import Simulator
from gem5.isas import ISA
import os
import m5

binary = CustomResource("matrixmaltiplication.x86")

# Loop frequencies from 600 MHz to 3.2 GHz in steps of 200 MHz
for freq in range(600, 3201, 200):
    freq_str = f"{freq}MHz"
    print(f"\n=== Running at {freq_str} ===")

    # Recreate components for every run
    cache_hierarchy = NoCache()
    memory = SingleChannelDDR3_1600("1GiB")
    processor = SimpleProcessor(cpu_type=CPUTypes.ATOMIC, isa=ISA.X86, num_cores=1)

    board = SimpleBoard(
        clk_freq=freq_str,
        processor=processor,
        memory=memory,
        cache_hierarchy=cache_hierarchy,
    )

    board.set_se_binary_workload(binary)

    # Create unique output dir for each frequency
    output_dir = os.path.join("freq_results", freq_str)
    os.makedirs(output_dir, exist_ok=True)
    m5.options.outdir = output_dir

    # Run gem5
    simulator = Simulator(board=board)
    simulator.run()

