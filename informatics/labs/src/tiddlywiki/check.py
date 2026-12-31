import json
import re
from pathlib import Path
from xml.etree import ElementTree

folder = Path(__file__).parent
html = (folder / "solar-system.html").read_text(encoding="utf-8")
store = html.split('<script class="tiddlywiki-tiddler-store" type="application/json">')[1]
items = json.loads(store.split("</script>")[0])
pages = {item["title"]: item for item in items}
for file in folder.glob("*.json"):
    for item in json.loads(file.read_text(encoding="utf-8")):
        assert pages[item["title"]] == item
        for link in re.findall(r"\[\[(.*?)\]\]", item["text"]):
            target = link.split("|")[-1]
            assert target.startswith("https://") or target in pages, target

ElementTree.fromstring(pages["Схема планет"]["text"])
assert pages["$:/DefaultTiddlers"]["text"] == "[[Солнечная система]]"
print("Заметки, внутренние ссылки и схема планет проверены.")
