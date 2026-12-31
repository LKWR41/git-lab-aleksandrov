from pathlib import Path
import math
import subprocess
import sys

program = Path(__file__).with_name("main.py")
cases = [(7, 19, -1, 0.21306334756444079), (8, 20, 0, 1),
         (9, 20, 1, -0.6601376730939907), (12, 20, -7 * math.pi, None)]
for month, age, x, answer in cases:
    data = f"2006\n8\n2026\n{month}\n{x}\n"
    result = subprocess.run([sys.executable, "-X", "utf8", program], input=data,
                            encoding="utf-8", capture_output=True, check=True)
    assert f"возраст - {age}\n" in result.stdout
    if answer is None:
        assert "деление на ноль" in result.stdout
    else:
        value = float(result.stdout.split("y = ")[1])
        assert math.isclose(value, answer)
print("Возраст, три ветви функции и деление на ноль проверены.")
