import math
import re
import subprocess
import sys
from pathlib import Path

program = Path(__file__).with_name("main.py")
result = subprocess.run([sys.executable, program], input="1\n2\n1\n0\n0\n",
                        text=True, capture_output=True, check=True)
numbers = [float(x) for x in re.findall(r"= (\S+)", result.stdout)]
expected = [103.9, math.e**2, math.log10(3.5), math.log10(3.5)**2,
            math.e**7 + 9.7**(math.log10(3.5)**2), 7.210418996260973, 346.54479377497825]
assert len(numbers) == len(expected)
for value, answer in zip(numbers, expected):
    assert math.isclose(value, answer), (value, answer)
print("Все семь значений верны.")
