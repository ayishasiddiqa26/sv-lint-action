import json
import subprocess
import sys
import os

files = sys.argv[1].split()
severity = sys.argv[2]

results = {}

for file in files:
    try:
        subprocess.run(
            ["verilator", "--lint-only", file],
            check=True,
            capture_output=True,
            text=True
        )

        results[file] = {
            "status": "PASS"
        }

    except subprocess.CalledProcessError:
        results[file] = {
            "status": "FAIL"
        }

json_result = json.dumps(results)

print(json_result)

with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write(f"result={json_result}\n")
