---
type: Explanation
title: CDK assertions and CI
description: Check that infrastructure assertions reject weakened templates in both languages.
tags: [cloud, cdk, testing]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: cdk-testing
  resource: https://docs.aws.amazon.com/cdk/v2/guide/testing.html
  title: Testing AWS CDK applications
- id: cdk-matchers
  resource: https://github.com/aws/aws-cdk/blob/v2.275.0/packages/aws-cdk-lib/assertions/README.md
  title: CDK 2.275.0 assertions and matchers
- id: s3-policy
  resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazon-s3-policy-keys.html
  title: S3 policy condition keys
- id: iam-conditions
  resource: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-logic-multiple-context-keys-or-values.html
  title: IAM evaluation of multiple conditions
- id: iam-principal
  resource: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html
  title: IAM Principal policy element
- id: s3-encryption
  resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html
  title: S3 default encryption FAQ
---

# CDK assertions and CI

CDK assertions check the CloudFormation template produced by your program. A passing test is useful only if it rejects the changes you want to prevent. Mutation testing checks that boundary by deliberately weakening temporary copies of a valid template.[^cdk-testing]

After the [paired lab setup](typescript-and-python-labs.md), run from the repository root:

```bash
python examples/cloud/aws/cdk/validate-lab.py --report cdk-contract-report.json
```

What it does: synthesizes both examples, compares their resources, and runs each language's actual assertions against positive and negative fixtures. Use the Python virtual environment with the lab dependencies installed. No deployment command is called.

## Why a partial TLS check can pass incorrectly

The earlier assertion looked for `Effect: Deny`, `Action: s3:*`, and a false `aws:SecureTransport` condition. It did not check the principal or resource scope, and its partial matcher accepted additional conditions. In a local reproduction, both language tests accepted all three changes: restricting the principal to one role, omitting object resources, and adding a VPC endpoint condition.

A deny restricted to one principal does not cover every caller.[^iam-principal] Bucket and object actions need their corresponding resource scope. Multiple condition operators are combined with AND, so an added endpoint condition narrows when that deny applies.[^s3-policy][^iam-conditions]

The corrected contract derives the bucket logical ID from the template, checks that the policy is attached to that bucket, and matches the complete TLS statement:

```typescript
Statement: Match.arrayWith([Match.objectEquals({
  Effect: "Deny", Action: "s3:*", Principal: { AWS: "*" },
  Resource: [bucketArn, { "Fn::Join": ["", [bucketArn, "/*"]] }],
  Condition: { Bool: { "aws:SecureTransport": "false" } },
})])
```

What it does: requires this lab's exact deny statement, including both bucket and object ARNs. `bucketArn` is derived earlier in [contract.ts](../../../../examples/cloud/aws/cdk/typescript/contract.ts); the Python [contract](../../../../examples/cloud/aws/cdk/python/contract.py) uses the equivalent matcher. This is a fragment, not a standalone program.

`objectLike` allows additional keys; `objectEquals` requires the full object shape. The outer array matcher allows other policy statements, while the required deny must remain complete. Ordinary bucket properties still use partial matching, so harmless tags can pass.[^cdk-matchers]

This exact shape is an intentional contract for this small lab, not a general IAM analyzer. Equivalent policy spellings or a deliberate service-principal exception require a reviewed contract change. AWS documents service-to-service network-context caveats; do not copy this policy into every production integration without that review.[^s3-policy]

## What the regression run proves

| Cases per language | Expected outcome |
| --- | --- |
| Baseline before and after mutations | Accepted |
| Added bucket tag | Accepted |
| Missing explicit encryption configuration | Rejected |
| Each of four public-access flags set false | Rejected separately |
| Suspended versioning | Rejected |
| Delete instead of Retain on deletion or replacement | Rejected separately |
| Missing bucket policy or policy attached elsewhere | Rejected separately |
| TLS Allow, inverted transport condition, restricted principal | Rejected separately |
| Bucket-only or object-only resources | Rejected separately |
| Additional condition narrowing the deny | Rejected |
| Malformed JSON | Execution fails; never counted as a contract rejection |

There are sixteen negative mutations per language. The fixtures are copied from each freshly synthesized template. Source stacks are never rewritten. Both synthesized `Resources` maps must match exactly, including logical IDs; key order in JSON objects is irrelevant.

The encryption mutation checks the explicit declaration. It does not show that removing the property would permit unencrypted new S3 uploads: S3 automatically applies baseline server-side encryption.[^s3-encryption]

The harness catches only the pinned SDK's assertion error representation. Parsing and template-construction failures remain fatal. SDK upgrades can change that representation; review the adapters rather than catching every exception as a successful negative case.

## CI and troubleshooting

The active [CDK workflow](../../../../.github/workflows/cdk-example-contracts.yml) installs the frozen TypeScript lockfile and the pinned direct Python requirements, then calls the same runner on pull requests and pushes to develop/main. It has read-only repository permission and no AWS authentication step. Python transitive dependencies are not locked; a complete hashed Python lock remains follow-up work. The [educational workflow](../../../../examples/cloud/aws/cdk/ci-workflow.yaml) preserves a manually triggered copy for reuse.

If a mutation is unexpectedly accepted, inspect that language's contract. If a valid baseline fails, compare the synthesized resources and the pinned versions before changing the expected shape. A missing Node executable or jsii/import failure is an environment error. A resource-map difference needs review even when both positive tests pass.

Synthesis runs application code. Keep untrusted jobs away from deployment credentials, and run any real deployment in a separately authorized stage. Fine-grained checks and reviewed template changes complement each other; snapshots alone can change with a CDK upgrade.[^cdk-testing]

## Evidence and limits

Official references reviewed on 2026-12-13, including the versioned CDK 2.275.0 assertion documentation. The original positive synthesis/assertion baseline was already recorded in the [October audit](../../../../governance/archive/knowledge-base-audit.md); this batch adds regression coverage. See the [lab evidence](typescript-and-python-labs.md#evidence-and-limits) for executed results and versions.

These checks examine generated templates. They do not execute IAM authorization, confirm account controls, upload objects, or prove CloudFormation deletion/replacement behavior. The pages remain draft with no assigned human reviewer.

## Related links

- [Paired TypeScript and Python lab](typescript-and-python-labs.md)
- [Deployment and troubleshooting](deployment-and-troubleshooting.md)
- [GitHub Actions security](../../../git/github-actions/security-secrets-and-permissions.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^cdk-testing]: [Testing AWS CDK applications](https://docs.aws.amazon.com/cdk/v2/guide/testing.html).
[^cdk-matchers]: [CDK 2.275.0 assertions and matchers](https://github.com/aws/aws-cdk/blob/v2.275.0/packages/aws-cdk-lib/assertions/README.md).
[^s3-policy]: [S3 policy condition keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazon-s3-policy-keys.html).
[^iam-conditions]: [IAM evaluation of multiple conditions](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-logic-multiple-context-keys-or-values.html).
[^s3-encryption]: [S3 default encryption FAQ](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html).

[^iam-principal]: [IAM Principal policy element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html).
