---
type: Explanation
title: CDK apps, stacks, constructs, and synthesis
description: Understand synthesis, environment selection and the resource identities hidden by passing property tests.
tags: [cloud, cdk, refactoring]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: stacks
  resource: https://docs.aws.amazon.com/cdk/v2/guide/stacks.html
  title: CDK stack API and dependencies
- id: identifiers
  resource: https://docs.aws.amazon.com/cdk/v2/guide/identifiers.html
  title: Construct paths and logical IDs
- id: resource-identity
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html
  title: CloudFormation logical and physical resource IDs
- id: context
  resource: https://docs.aws.amazon.com/cdk/v2/guide/context.html
  title: Context values and caching
- id: environments
  resource: https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html
  title: CDK environment configuration and precedence
- id: synthesis
  resource: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-synth.html
  title: CDK synthesis command
- id: refactor
  resource: https://docs.aws.amazon.com/cdk/v2/guide/refactor.html
  title: Resource-preserving CDK refactoring
---

# CDK apps, stacks, constructs, and synthesis

An app contains stacks, and each stack contains a tree of constructs. A construct's position in that tree helps determine the CloudFormation identity of its resources. Understanding that identity matters when reorganizing code, especially around stored data.[^stacks][^identifiers]

For example:

```text
App
  KbIdentityLab (stack)
    Data (bucket construct)
      Resource (CloudFormation bucket)
```

What it does: shows the relationship between the program's containers and the resource CloudFormation will track. The TypeScript variable holding `Data` is separate from the construct ID and its path.[^identifiers]

## Four different identities

| Name | Meaning | Review concern |
| --- | --- | --- |
| Source variable | A language reference such as `dataBucket`. | Renaming a variable alone does not rename the construct. |
| Construct ID/path | The ID supplied under a scope, such as `KbIdentityLab/Data`. | Changing a scope or ID can change generated resource IDs. |
| Logical ID | A key in the template's `Resources` map. | CloudFormation tracks the resource through deployments using this ID. |
| Physical resource | The actual AWS bucket, table or other object. | A new logical resource is not a data migration. |

Logical and physical IDs serve different purposes in CloudFormation.[^resource-identity]

Construct IDs must be unique within their scope. CDK derives logical IDs from construct paths with documented normalization rules; do not guess an ID by concatenating source names.[^identifiers]

## See an identity change locally

After the TypeScript dependency installation in the [paired lab](typescript-and-python-labs.md), run from the repository root:

```bash
pnpm --dir examples/cloud/aws/cdk/typescript exec tsx identity-lab.ts
```

What it does: synthesizes five temporary variants of a protected bucket: baseline, repeat, renamed ID, an added parent scope, and a wrapper using `Default`. It runs the existing security contract against every variant, compares resource maps, and removes its generated assemblies. This script makes no AWS calls.

Expected result: all security contracts pass, but the rename and added-scope cases each show removed and added bucket/policy IDs. A property assertion can verify encryption and TLS while missing a resource identity change. Read the actual `changes` output rather than hard-coding the generated ID in your own application.

The `Default` wrapper case demonstrates a documented path-normalization technique for extracting a construct while preserving its generated identity. The script requires the complete resource maps to remain equal for this particular example. That result does not prove that every wrapper or third-party construct preserves identity.[^identifiers]

A changed logical ID can lead to creating a new resource and removing the old logical resource during ordinary deployment. Retention can leave the old physical bucket behind, but does not move its objects into the new bucket. Review this separately from a property's CloudFormation replacement behavior.[^identifiers]

## Synthesis and context

Synthesis turns the construct tree into a **cloud assembly**: templates plus information the Toolkit uses for deployment. In the paired lab, `pnpm synth` runs `tsx app.ts`, which calls `App.synth()` directly. It does not run the CDK CLI command with the same name.[^synthesis]

Context is configuration attached to constructs. Some values are cached results of AWS lookups, such as available zones or an AMI choice. Review relevant `cdk.json` and `cdk.context.json` changes alongside source code; refreshing cached context can change the next generated template.[^context]

The supplied examples have no lookups or asset bundling. That is why their synthesis is local. A different app can execute lookups, bundling programs or arbitrary application code during synthesis. Do not equate every synthesis job with an offline or credential-free operation.

## Environments and stack dependencies

A deployment environment is an AWS account and Region. A stack can bind these explicitly through `env`, obtain them from CLI-provided configuration, or remain environment-agnostic until deployment. Explicit stack configuration takes precedence over profile defaults. A profile supplying credentials does not automatically retarget an explicitly configured stack.[^environments]

Recommendation: name the intended account and Region in the deployment review, inspect the app's `env` logic, and verify credentials separately. Keep secrets out of committed configuration and synthesized outputs. Do not use account discovery as a substitute for checking the intended target.

Cross-stack references introduce dependencies, often using CloudFormation exports/imports. An export that another stack still imports cannot simply disappear. Treat those interfaces as a lifecycle decision; splitting code into more stacks does not remove deployment coupling.[^stacks]

## Resource-preserving refactoring is a separate operation

AWS also provides the preview `cdk refactor` workflow for supported identity moves against deployed state. It requires `--unstable=refactor`, operates separately from property changes or resource additions/deletions, and has environment and mapping limitations. A local template comparison does not execute this workflow.[^refactor]

Use the [deployment guide](deployment-and-troubleshooting.md#separate-refactoring-from-updating) to distinguish that account-backed operation from this local identity demonstration.

## Evidence and limits

Official sources reviewed on 2026-12-13. The identity example targets aws-cdk-lib 2.275.0 and constructs 10.8.1 with the existing tsx 4.23.15/Node 24 toolchain. The [local report](../../../../examples/cloud/aws/cdk/local-identity-evidence.json) records seven passing checks on Windows with Node 24.24.0, including five accepted security contracts, changed rename/move IDs, the preserved Default-wrapper map, per-resource retention and temporary cleanup. Source hashes identify the tested code. Exact generated IDs are version-specific observations, not a stable naming API.

No deployed resource was renamed, moved, replaced or deleted. CloudFormation exports, context lookups and cross-account behavior remain source-reviewed explanations, not executed AWS drills. This page remains draft with no assigned human reviewer.

## Related links

- [Fundamentals and comparisons](fundamentals-and-comparisons.md)
- [Identity example source](../../../../examples/cloud/aws/cdk/typescript/identity-lab.ts)
- [Assertions and CI](assertions-and-ci.md)
- [Deployment and troubleshooting](deployment-and-troubleshooting.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^stacks]: [CDK stack API and dependencies](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html).
[^identifiers]: [Construct paths and logical IDs](https://docs.aws.amazon.com/cdk/v2/guide/identifiers.html).
[^context]: [Context values and caching](https://docs.aws.amazon.com/cdk/v2/guide/context.html).
[^environments]: [CDK environment configuration and precedence](https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html).
[^synthesis]: [CDK synthesis command](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-synth.html).
[^refactor]: [Resource-preserving CDK refactoring](https://docs.aws.amazon.com/cdk/v2/guide/refactor.html).

[^resource-identity]: [CloudFormation logical and physical resource IDs](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html).
