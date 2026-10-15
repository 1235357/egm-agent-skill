# Minimal incomplete workspace

This original synthetic example demonstrates workspace preparation and an intentionally incomplete readiness request. It contains no source text, certified review, or claimed reading. The commands below are reproducible instructions, not an observed result record. Runtime verification scope and the completed follow-on are stated in the repository README.

Run from the repository root in an authorized Python environment. Save the following as a temporary script outside the repository, or run it in a Python session. It creates a new temporary directory and prints its path; keep that path for subsequent commands.

```python
import json
import tempfile
from pathlib import Path

repo = Path.cwd()
workspace = Path(tempfile.mkdtemp(prefix="egm-example-"))
templates = repo / "elephant-goldfish" / "templates"
for name in ("task", "adoption"):
    data = json.loads((templates / (name + ".json")).read_text(encoding="utf-8"))
    (workspace / (name + ".json")).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
(workspace / "concepts.md").write_text(
    "Synthetic example: inspect incomplete evidence without executing task code.\n",
    encoding="utf-8",
)
(workspace / "design.md").write_text(
    "# Problem\nDemonstrate incomplete readiness.\n"
    "# Technical plan\nFreeze original synthetic inputs, then inspect refusal.\n"
    "# Alternatives\nDo not fabricate source reading or independent reviews.\n"
    "# Detailed implementation\nNo task implementation or test execution.\n",
    encoding="utf-8",
)
print(workspace)
```

Replace WORKSPACE below with the printed absolute path. A path containing spaces needs shell-appropriate quoting. A symlink root/ancestor is unsupported; select a real permitted temporary directory if your platform's default temporary path is an alias.

```sh
python -B elephant-goldfish/scripts/egm_gate.py freeze-design --root WORKSPACE
python -B elephant-goldfish/scripts/egm_gate.py gate --root WORKSPACE --stage readiness
```

Contract expectation: freeze may create the design manifest because incomplete adoption is allowed at snapshot time; readiness must reject incomplete adoption and/or missing review evidence with nonzero exit. Inspect actual JSON and exit status before reporting what occurred. No result is asserted here. Do not change adoption to complete or manufacture no-blocker reports merely to make the example pass.

## Turn a workspace into a real task

The agent should replace every placeholder from actual evidence, define a bounded task and actual authority, complete its own required source reading, and create a self-contained design. Pin any neutral protocol as an explicit design input. Freeze, obtain actual independent reviews, and reconcile all current findings in design-ledger.json. Templates contain no implicit approval.

For an implementation task, use mode=implementation, enumerate source/test/config paths, and map each acceptance criterion to an actual unittest ID. Include tests/__init__.py and every Python helper under the discovery tree in test_files, not just test*.py. Obtain readiness before implementation; then freeze implementation, run authorized tests, obtain actual code review, reconcile code-ledger.json, and request completion. See the [exact contract](../../elephant-goldfish/references/evidence-contract.md).

The template review is deliberately blocked, with a zero placeholder digest and access gap. It is not a real cold review. The ledger deliberately leaves a finding under investigation. Source hashes in the adoption template identify expected versions only; read_segments is empty and status is incomplete.

Synthetic fixtures can exercise parser behavior without private source text. They do not demonstrate source adoption, genuine independent criticism, or successful self-application. That evidence belongs in the separate [self-application record](../self-application/README.md).
