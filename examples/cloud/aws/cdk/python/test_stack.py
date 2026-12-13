"""Run the positive stack contract or the driver's temporary mutation cases."""
import json
from pathlib import Path
import sys

from aws_cdk import App
from aws_cdk.assertions import Template
from contract import assert_contract
from stack import create_stack

if len(sys.argv) > 1 and sys.argv[1] == "--cases":
    cases = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    results = {}
    for item in cases:
        # Invalid JSON and template construction failures are execution errors.
        template = Template.from_json(json.loads(Path(item["path"]).read_text(encoding="utf-8")))
        accepted = True
        try:
            assert_contract(template)
        except RuntimeError as error:
            # jsii wraps CDK's AssertionError in RuntimeError in this pinned SDK.
            if not str(error).startswith("AssertionError:"):
                raise
            accepted = False
        if accepted != item["accepted"]:
            raise AssertionError(f"Unexpected contract result: {item['name']}")
        results[item["name"]] = "accepted" if accepted else "rejected"
    print("CDK_CONTRACT_REPORT=" + json.dumps(results))
else:
    assert_contract(Template.from_stack(create_stack(App())))
    print("CDK Python security assertions passed")
