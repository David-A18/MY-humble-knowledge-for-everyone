---
type: Troubleshooting Guide
title: CDK deployment, updates, and troubleshooting
description: Diagnose CDK deployment failures while keeping environment, preview, refactoring and retention boundaries clear.
tags: [cloud, cdk, troubleshooting]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: stack-events
  resource: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-events.html
  title: AWS CLI describe-stack-events
- id: caller-identity
  resource: https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html
  title: AWS CLI get-caller-identity
- id: environments
  resource: https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html
  title: CDK environment configuration
- id: cdk-bootstrap
  resource: https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html
  title: Bootstrap environments and deployment roles
- id: cdk-diff
  resource: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.html
  title: CDK diff methods
- id: cdk-versioning
  resource: https://docs.aws.amazon.com/cdk/v2/guide/versioning.html
  title: Toolkit and assembly schema compatibility
- id: cdk-troubleshooting
  resource: https://docs.aws.amazon.com/cdk/v2/guide/troubleshooting.html
  title: Common CDK deployment issues
- id: rollback-recovery
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html
  title: Continue a failed update rollback
- id: deletion-policy
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html
  title: CloudFormation DeletionPolicy
- id: replacement-policy
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html
  title: CloudFormation UpdateReplacePolicy
- id: cdk-deploy
  resource: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-deploy.html
  title: CDK deploy command
- id: cdk-destroy
  resource: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-destroy.html
  title: CDK destroy command
- id: refactor
  resource: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-refactor.html
  title: Preview CDK refactor command
---

# CDK deployment, updates, and troubleshooting

When a deployment fails, identify the account, Region, stack and failing resource before trying again. Separate a program or dependency error from a failure recorded by CloudFormation. Retrying the same deployment will not explain which stage failed.

For an existing stack, start with an authorized read of its recent events:

```bash
aws cloudformation describe-stack-events --stack-name KbDocsLab \
  --profile kb-sandbox --region eu-west-1 --max-items 20 \
  --query 'StackEvents[].[Timestamp,LogicalResourceId,ResourceStatus,ResourceStatusReason]' \
  --output table --no-cli-pager
```

What it does: reads the newest events for the named stack in a specific account profile and Region. Replace the illustrative target with your intended stack. Use the unique stack ID for a deleted stack, and rerun without `--max-items 20` if the relevant failure is outside the first twenty events. The command needs AWS access; no sample output here claims a real account run.[^stack-events]

## Locate the failing stage

| Symptom | Inspect first | Next action |
| --- | --- | --- |
| Import, jsii or app-start error | Active interpreter, Node and local dependencies | Reproduce the local [paired assertions](typescript-and-python-labs.md) before attempting deployment. |
| Cloud assembly schema mismatch | Installed CLI and generated assembly version | Use a Toolkit compatible with the library's assembly schema. |
| `--app is required` | Working directory, app command or `cdk.json` | Supply the app command explicitly; the supplied TypeScript project has no `cdk.json`. |
| Missing bootstrap bucket or staging permission | Intended account/Region and bootstrap stack | Check whether that environment was bootstrapped and whether the caller can use its roles. |
| Resource creation/update failure | The resource's event reason | Distinguish permissions, quota, naming and service configuration; fix the reported cause. |
| `UPDATE_ROLLBACK_FAILED` | Rollback event and failed resource | Restore the rollback prerequisites before continuing recovery. |
| Bucket remains after destroy | Generated per-resource deletion policy | Check retention before treating remaining storage as a failed cleanup. |

Toolkit compatibility is based on the cloud assembly schema; the CLI and `aws-cdk-lib` version numbers need not match numerically. Missing app configuration, bootstrap storage and retained resources are documented CDK failure cases.[^cdk-versioning][^cdk-troubleshooting]

Record the failing operation, sanitized event reason and intended environment. Remove account-specific identifiers or credentials before sharing diagnostics.

## Confirm identity and target separately

The following Bash setup makes the example Region explicit:

```bash
export AWS_REGION=eu-west-1
export AWS_DEFAULT_REGION=eu-west-1
aws sts get-caller-identity --profile kb-sandbox --region eu-west-1
```

What it does: selects a Region for this shell and reads the base caller's account and identity. Confirm that these match the intended sandbox. A successful identity read does not prove permission to bootstrap, assume deployment roles or execute a CloudFormation change.[^caller-identity]

Inspect the stack's `env` configuration as well. An explicit account/Region in code takes precedence over profile defaults. The supplied lab stack is environment-agnostic, but a modified app might not be. Use the same reviewed profile and target through bootstrap, preview and deployment; avoid relying on an unrelated shell's defaults.[^environments]

## Bootstrap and review the preview method

Bootstrap prepares deployment resources in an account/Region, including asset storage and roles. The default stack is `CDKToolkit`; it can serve several CDK applications. Review the trust relationships and CloudFormation execution permissions, and keep ownership of the shared bootstrap stack separate from application cleanup.[^cdk-bootstrap]

The bootstrap command below creates or updates AWS resources. It is an educational example for an authorized sandbox and was not executed in this review. Run CDK commands from `examples/cloud/aws/cdk/typescript` after installing the pinned dependencies; replace the sample account with the account verified above.

```bash
pnpm exec cdk bootstrap aws://111122223333/eu-west-1 --profile kb-sandbox
```

What it does: prepares the specified account and Region, rather than assuming that bootstrapping one environment prepares all others. The base caller and any delegated roles need the permissions required by that environment's bootstrap design.[^cdk-bootstrap]

Choose how to compare the proposed application with deployed state:

```bash
pnpm exec cdk diff KbDocsLab --app 'pnpm exec tsx app.ts' \
  --profile kb-sandbox --method=template
```

What it does: reads the deployed stack and compares templates without requesting a replacement-analysis change set. It still needs AWS access. The result is less precise about replacements than a change-set-backed comparison; it is not the local synthesis lab.[^cdk-diff]

The default `--method=auto` attempts a CloudFormation change set and falls back to template comparison if that cannot be created. `--method=change-set` requires that path to succeed. Neither preview executes the proposed resource changes, but creating a change set is an AWS write and needs appropriate permissions. The older `--change-set` switch is deprecated in the reviewed CLI; use `--method`.[^cdk-diff]

## Deploy only after reviewing the result

Review added/removed logical IDs, replacement-sensitive properties, access changes and retained resources. A green property test is useful evidence but does not prove resource identity is preserved. Use the [local identity demonstration](apps-stacks-and-constructs.md#see-an-identity-change-locally) to see that distinction.

This command applies infrastructure changes and can incur costs:

```bash
pnpm exec cdk deploy KbDocsLab --app 'pnpm exec tsx app.ts' --profile kb-sandbox
```

What it does: asks CDK to deploy the selected application stack through CloudFormation. Follow the generated review and confirmation flow; do not treat successful template tests as account authorization or service acceptance. This account-backed step was not run here.[^cdk-deploy]

## Separate refactoring from updating

A construct rename or move is an identity change. AWS's resource-preserving `cdk refactor` feature is a separate preview workflow against deployed state. It requires `--unstable=refactor`, accepts supported identity moves rather than added/deleted resources or property changes, and can require explicit mappings when several matches are possible.[^refactor]

A diagnostic example for an already deployed, separately reviewed refactor is:

```bash
pnpm exec cdk refactor KbDocsLab --app 'pnpm exec tsx app.ts' \
  --profile kb-sandbox --unstable=refactor --dry-run
```

What it does: requests a mapping preview without applying the refactor. It still inspects AWS state and is not an offline simulation. Do not remove `--dry-run` as part of the local tutorial. No deployed-state mapping or resource move was executed in this review.[^refactor]

## Recover rollback and inventory retained resources

For `UPDATE_ROLLBACK_FAILED`, diagnose the specific rollback failure, repair the missing permission/resource prerequisite where appropriate, and use AWS's documented continue-rollback process. Skipping resources is a recovery exception: CloudFormation can mark them complete while their actual state remains inconsistent with the template. Reconcile them before the next update.[^rollback-recovery]

Deletion and replacement are separate lifecycle events. `DeletionPolicy: Retain` preserves the old resource during stack deletion or template removal; `UpdateReplacePolicy: Retain` controls the old physical resource when a property update replaces it. Retention does not copy data or keep the resource managed by its former stack.[^deletion-policy][^replacement-policy]

For a separately authorized application cleanup:

```bash
pnpm exec cdk destroy KbDocsLab --app 'pnpm exec tsx app.ts' --profile kb-sandbox
```

What it does: deletes the application stack after confirmation, subject to each resource's deletion policy.[^cdk-destroy] In the supplied lab template the bucket is retained, while its separate bucket-policy resource has no retention attributes. Do not assume TLS policy protection survives simply because the bucket does. Inventory retained storage, ownership, access controls and continuing charges; do not delete the shared bootstrap stack to clean up one application.[^deletion-policy][^cdk-bootstrap]

## Evidence and limits

Official references reviewed on 2026-12-13. CLI 2.1146.1 help was checked locally for diff methods and refactor options with Node 24.24.0; the library baseline is aws-cdk-lib 2.275.0 and constructs 10.8.1. The [paired lab](typescript-and-python-labs.md#evidence-and-limits) and local identity example provide template evidence only.

The AWS CLI queries, bootstrap, deployed-state diff/refactor, deploy, rollback and destroy procedures are source-reviewed educational steps. None was executed against an AWS account. Actual role authorization, account controls, retention and recovery behavior remain open evidence. This page remains draft with no assigned human reviewer.

## Related links

- [Apps, stacks, constructs and identity](apps-stacks-and-constructs.md)
- [Paired local lab](typescript-and-python-labs.md)
- [Assertions and CI](assertions-and-ci.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^stack-events]: [AWS CLI describe-stack-events](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-events.html).
[^caller-identity]: [AWS CLI get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html).
[^environments]: [CDK environment configuration](https://docs.aws.amazon.com/cdk/v2/guide/configure-env.html).
[^cdk-bootstrap]: [Bootstrap environments and deployment roles](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html).
[^cdk-diff]: [CDK diff methods](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.html).
[^cdk-versioning]: [Toolkit and assembly schema compatibility](https://docs.aws.amazon.com/cdk/v2/guide/versioning.html).
[^cdk-troubleshooting]: [Common CDK deployment issues](https://docs.aws.amazon.com/cdk/v2/guide/troubleshooting.html).
[^rollback-recovery]: [Continue a failed update rollback](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html).
[^deletion-policy]: [CloudFormation DeletionPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html).
[^replacement-policy]: [CloudFormation UpdateReplacePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html).
[^refactor]: [Preview CDK refactor command](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-refactor.html).

[^cdk-deploy]: [CDK deploy command](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-deploy.html).
[^cdk-destroy]: [CDK destroy command](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-destroy.html).
