import { readFileSync } from "node:fs";
import { App } from "aws-cdk-lib";
import { Template } from "aws-cdk-lib/assertions";
import { createStack } from "./stack";
import { assertContract } from "./contract";

if (process.argv[2] === "--cases") {
  const cases = JSON.parse(readFileSync(process.argv[3], "utf8"));
  const results: Record<string, string> = {};
  for (const item of cases) {
    // Parsing/SDK construction errors must fail the run, never count as rejection.
    const template = Template.fromJSON(JSON.parse(readFileSync(item.path, "utf8")));
    let accepted = true;
    try { assertContract(template); }
    catch (error) {
      if (!(error instanceof Error) || error.name !== "AssertionError") throw error;
      accepted = false;
    }
    if (accepted !== item.accepted) throw new Error(`Unexpected contract result: ${item.name}`);
    results[item.name] = accepted ? "accepted" : "rejected";
  }
  console.log("CDK_CONTRACT_REPORT=" + JSON.stringify(results));
} else {
  assertContract(Template.fromStack(createStack(new App())));
  console.log("CDK TypeScript security assertions passed");
}
