import re
import subprocess
import sys
from pathlib import Path

program = Path(__file__).with_name("main.py")
for seconds, time in [(0, [0, 0, 0]), (59, [0, 0, 59]), (60, [0, 1, 0]),
                      (3600, [1, 0, 0]), (3661, [1, 1, 1]), (90000, [25, 0, 0])]:
    result = subprocess.run([sys.executable, program], input=f"2\n3\n4\n{seconds}\n",
                            text=True, capture_output=True, check=True)
    numbers = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", result.stdout)]
    assert numbers == [24, 52] + time, numbers
print("Объём, площадь и шесть вариантов длительности проверены.")
