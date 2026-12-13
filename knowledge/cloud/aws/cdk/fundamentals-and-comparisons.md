---
type: Explanation
title: AWS CDK fundamentals and comparisons
description: Choose CDK by understanding how application code becomes a CloudFormation deployment.
tags: [cloud, cdk, infrastructure-as-code]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: aws-cdk-v2
  resource: https://docs.aws.amazon.com/cdk/v2/guide/home.html
  title: What is the AWS CDK?
- id: cdk-constructs
  resource: https://docs.aws.amazon.com/cdk/v2/guide/constructs.html
  title: CDK constructs and abstraction levels
- id: cdk-stacks
  resource: https://docs.aws.amazon.com/cdk/v2/guide/stacks.html
  title: CDK stacks as deployment units
- id: terraform-model
  resource: https://developer.hashicorp.com/terraform/intro
  title: Terraform workflow and providers
- id: crossplane-model
  resource: https://docs.crossplane.io/latest/whats-crossplane/
  title: Crossplane control planes
- id: cdk-versioning
  resource: https://docs.aws.amazon.com/cdk/v2/guide/versioning.html
  title: CDK versioning and Toolkit compatibility
---

# AWS CDK fundamentals and comparisons

The AWS Cloud Development Kit (CDK) lets you describe AWS infrastructure using a programming language. Your program produces CloudFormation templates; CloudFormation creates and updates the resources. CDK is useful when your team wants reusable infrastructure components and ordinary language tooling around those templates.[^aws-cdk-v2]

For example, the supplied [TypeScript stack](../../../../examples/cloud/aws/cdk/typescript/stack.ts) declares a storage component:

```typescript
new s3.Bucket(stack, "Data", {
  encryption: s3.BucketEncryption.S3_MANAGED,
  blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
  versioned: true,
  enforceSSL: true,
  removalPolicy: RemovalPolicy.RETAIN,
});
```

What it does: creates a CDK construct representing a bucket with explicit storage and access settings. This is a fragment from the runnable example, where the imports and `stack` are defined. Running application code builds a description; deploying that description is a separate operation.[^cdk-constructs]

## From a program to an AWS resource

```mermaid
flowchart LR
  P[Program and configuration] --> T[Construct tree]
  T --> S[Synthesis]
  S --> A[Cloud assembly and templates]
  A --> R[Tests and change review]
  R --> C[CloudFormation deployment]
  C --> W[AWS resources]
```

What it does: separates the program that describes infrastructure from the service that deploys it. The cloud assembly is the generated collection of templates and supporting deployment information.[^aws-cdk-v2]

A loop can create several construct instances during synthesis. It does not keep running as a controller after deployment. An **app** groups the program's stacks; a **stack** is a deployment unit that becomes a CloudFormation stack. Choose stack boundaries around lifecycle and dependencies, rather than automatically putting each resource in its own stack.[^cdk-stacks]

## Why use constructs?

A construct is a reusable building block. The common abstraction levels are:[^cdk-constructs]

| Level | Example | What you control |
| --- | --- | --- |
| L1 | `s3.CfnBucket` | CloudFormation resource properties directly. |
| L2 | `s3.Bucket` | A resource-oriented API with defaults and supporting behavior. |
| L3 | An application pattern | Several components wired into a reusable solution. |

Higher-level code can produce more than one resource. In this example, requiring SSL also produces a bucket policy. Review the generated output and its permissions before relying on an abstraction. The [paired lab](typescript-and-python-labs.md) checks both the bucket and policy rather than counting only the construct in source code.

My recommended starting point is an existing L2 construct for a well-understood service, with focused tests for the requirements your team cares about. Use an L1 when you need explicit properties that the higher-level interface does not expose. An abstraction saves repeated wiring; it does not decide your data lifecycle, access model or recovery requirements.

## Choose the operational model first

These are selection criteria, not adoption rankings:

| Approach | How changes reach infrastructure | Consider it when |
| --- | --- | --- |
| CloudFormation templates | AWS manages resources as stacks. | Your team wants to author the deployment format directly. |
| AWS CDK | Language constructs synthesize CloudFormation stacks. | Reusable components and code-level testing help your AWS workflow. |
| Terraform | Providers, plans, apply and recorded state. | Your team needs a provider-based workflow across several systems. |
| Crossplane | A control plane reconciles declarative resource APIs. | Your platform needs an API and ongoing reconciliation. |

The first two share the CloudFormation deployment model. Terraform's provider/state workflow and Crossplane's control-plane model have different operational responsibilities; compare those responsibilities, existing skills and ownership before choosing.[^aws-cdk-v2][^terraform-model][^crossplane-model]

Keep one clearly defined manager for each resource lifecycle. If teams combine tools, document the handoff and recovery owner rather than assuming their desired states agree. The repository's [Terraform](../../../terraform/index.md) and [Crossplane](../../../kubernetes/crossplane/index.md) sections explain those workflows in more detail.

## What still needs review?

Review generated resource identities, access policies, dependencies and retention. A successful synthesis proves that a template was generated, not that an AWS account will authorize or complete the deployment. A security assertion can remain green even when a construct rename changes a logical ID; see the [identity example](apps-stacks-and-constructs.md#see-an-identity-change-locally).

Pin the library and Toolkit independently. Compatibility depends on the cloud assembly schema supported by the Toolkit, so comparing their version numbers numerically is not a reliable compatibility test. Review generated changes when upgrading dependencies.[^cdk-versioning]

## Evidence and limits

Official references reviewed on 2026-12-13. This series covers the AWS CDK v2 Construct Library and its CloudFormation deployment model. The examples use aws-cdk-lib 2.275.0, constructs 10.8.1 and CDK CLI 2.1146.1; these are a recorded lab baseline, not a claim that they are the latest releases.

The [paired lab evidence](typescript-and-python-labs.md#evidence-and-limits) records synthesis and contract testing. The comparison table gives decision criteria, not a benchmark of providers or controllers. No cloud deployment, account authorization or independent reader trial is claimed. This page remains draft with no assigned human reviewer.

## Related links

- [Apps, stacks, constructs and identity](apps-stacks-and-constructs.md)
- [Paired TypeScript and Python lab](typescript-and-python-labs.md)
- [Assertions and CI](assertions-and-ci.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^aws-cdk-v2]: [What is the AWS CDK?](https://docs.aws.amazon.com/cdk/v2/guide/home.html).
[^cdk-constructs]: [CDK constructs and abstraction levels](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html).
[^cdk-stacks]: [CDK stacks as deployment units](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html).
[^terraform-model]: [Terraform workflow and providers](https://developer.hashicorp.com/terraform/intro).
[^crossplane-model]: [Crossplane control planes](https://docs.crossplane.io/latest/whats-crossplane/).
[^cdk-versioning]: [CDK versioning and Toolkit compatibility](https://docs.aws.amazon.com/cdk/v2/guide/versioning.html).
