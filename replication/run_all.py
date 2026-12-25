"""Run the five programs and compare their output with expected_output.txt."""
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

def run(program):
    return subprocess.check_output([sys.executable, "-I", str(program)],
                                   cwd=program.parent,text=True)
GROUPS = [
    ("Declaration game, rounding, examples, blocks",
     ["declaration_game_law.py", "continuous_rounding.py",
      "equilibrium_examples.py", "block_score_identities.py"]),
    ("Binary encoding", ["binary_encoding.py"]),
]
CLOSING = ("\nAll five programs passed. These are finite checks, "
           "not formal proof of the infinite-game theorems.\n")
result = "\n".join("== "+title+" ==\n"+"".join(run(ROOT/p) for p in programs)
                   for title, programs in GROUPS)
print(result,end='')
if result+CLOSING != (ROOT/"expected_output.txt").read_text():
    raise AssertionError("Output differs from expected_output.txt")
print(CLOSING,end='')
