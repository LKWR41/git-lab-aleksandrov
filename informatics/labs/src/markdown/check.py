from pathlib import Path
import re

folder = Path(__file__).parent
for name in ["lb08-markdown.md", "sorting-practice.md"]:
    text = (folder / name).read_text(encoding="utf-8")
    code = re.search(r"```python\n(.*?)\n```", text, re.S).group(1)
    exec(code)

print("Проверены пять списков. Исходные данные не изменились.")
