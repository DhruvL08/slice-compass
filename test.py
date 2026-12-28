from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result == [2,1,17]
assert run(example["affine"], result, True) == example["point"]
print("Checks passed")
