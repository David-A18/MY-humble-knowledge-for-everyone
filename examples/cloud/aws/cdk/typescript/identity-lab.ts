/** Show why a security assertion is not a resource-identity assertion. No AWS calls. */
import assert from "node:assert/strict";
import { mkdtempSync, realpathSync, rmSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { basename, dirname, join } from "node:path";
import { App, Stack, RemovalPolicy } from "aws-cdk-lib";
import * as s3 from "aws-cdk-lib/aws-s3";
import { Construct } from "constructs";
import { Template } from "aws-cdk-lib/assertions";
import { assertContract } from "./contract";

type Mode = "baseline" | "repeat" | "renamed" | "moved" | "default-wrapper";
const parent = realpathSync(tmpdir());
const directory = mkdtempSync(join(parent, "kb-cdk-identity-"));
const checks: Record<string, boolean> = {};
const snapshots: Record<string, any> = {};

function synthesize(mode: Mode): any {
  const app = new App({ outdir: join(directory, mode) });
  const stack = new Stack(app, "KbIdentityLab");
  let scope: Construct = stack;
  let id = mode === "renamed" ? "Records" : "Data";
  if (mode === "moved") scope = new Construct(stack, "Storage");
  if (mode === "default-wrapper") {
    scope = new Construct(stack, "Data");
    id = "Default";
  }
  new s3.Bucket(scope, id, {
    encryption: s3.BucketEncryption.S3_MANAGED,
    blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
    versioned: true,
    enforceSSL: true,
    removalPolicy: RemovalPolicy.RETAIN,
  });
  assertContract(Template.fromStack(stack));
  return app.synth().getStackArtifact(stack.artifactId).template.Resources;
}

function bucketId(resources: any): string {
  return Object.keys(resources).find(id => resources[id].Type === "AWS::S3::Bucket")!;
}

try {
  for (const mode of ["baseline", "repeat", "renamed", "moved", "default-wrapper"] as Mode[]) {
    snapshots[mode] = synthesize(mode);
  }
  checks.all_five_security_contracts_pass = true;
  assert.deepEqual(snapshots.baseline, snapshots.repeat);
  checks.repeat_resources_identical = true;
  const changes: Record<string, any> = {};
  for (const mode of ["renamed", "moved"]) {
    const before = bucketId(snapshots.baseline);
    const after = bucketId(snapshots[mode]);
    assert.notEqual(before, after);
    changes[mode] = {
      bucket_before: before, bucket_after: after,
      removed: Object.keys(snapshots.baseline).filter(id => !(id in snapshots[mode])),
      added: Object.keys(snapshots[mode]).filter(id => !(id in snapshots.baseline)),
    };
    assert.equal(changes[mode].removed.length, 2);
    assert.equal(changes[mode].added.length, 2);
    checks[`${mode}_identity_changes_despite_passing_contract`] = true;
  }
  assert.deepEqual(snapshots.baseline, snapshots["default-wrapper"]);
  checks.default_wrapper_resources_identical = true;
  const bucket = snapshots.baseline[bucketId(snapshots.baseline)];
  assert.equal(bucket.DeletionPolicy, "Retain");
  assert.equal(bucket.UpdateReplacePolicy, "Retain");
  const policy: any = Object.values(snapshots.baseline).find((r: any) => r.Type === "AWS::S3::BucketPolicy");
  assert.equal(policy.DeletionPolicy, undefined);
  assert.equal(policy.UpdateReplacePolicy, undefined);
  checks.retention_is_per_resource = true;
  // Store only observations; generated assemblies are removed in finally.
  snapshots.report = { scope: "local synthesis; no deployed-resource refactor", changes };
} finally {
  if (dirname(realpathSync(directory)) !== parent || !basename(directory).startsWith("kb-cdk-identity-")) {
    throw new Error("Temporary cleanup path is outside this lab's allocation");
  }
  rmSync(directory, { recursive: true });
}
checks.temporary_directory_removed = !existsSync(directory);
assert.equal(checks.temporary_directory_removed, true);
console.log(JSON.stringify({ ...snapshots.report, node: process.version, checks }, null, 2));
