---
type: Tutorial
title: Equivalent TypeScript and Python CDK labs
description: Synthesize matching S3 stacks and test that weakened security and retention templates fail.
tags: [cloud, cdk, testing]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: cdk-testing
  resource: https://docs.aws.amazon.com/cdk/v2/guide/testing.html
  title: Testing AWS CDK applications
- id: s3-bucket-construct
  resource: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3.Bucket.html
  title: S3 Bucket construct
- id: deletion-policy
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html
  title: CloudFormation DeletionPolicy
- id: replacement-policy
  resource: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html
  title: CloudFormation UpdateReplacePolicy
---

# Equivalent TypeScript and Python CDK labs

Build the same S3 stack in two languages, then check whether the tests catch weakened templates. You will work with local CloudFormation files and temporary fixtures. This exercise needs no AWS account, credentials, bootstrap, or deployment.[^cdk-testing]

Start at the repository root with Node 24, pnpm 11.25.0 and Python 3.13 available:

```bash
pnpm --dir examples/cloud/aws/cdk/typescript install --frozen-lockfile --ignore-scripts
python -m venv .venv-cdk
```

What it does: installs TypeScript dependencies using the committed lockfile and creates an isolated Python environment. Keep the environment at the repository root for the following commands.

## Install Python dependencies

On Linux or macOS:

```bash
.venv-cdk/bin/python -m pip install -r examples/cloud/aws/cdk/python/requirements.txt
```

What it does: installs the example's direct Python dependencies. Use this environment's interpreter for the runner below.

On Windows PowerShell:

```powershell
.venv-cdk/Scripts/python.exe -m pip install -r examples/cloud/aws/cdk/python/requirements.txt
```

What it does: performs the same installation without activating the environment. Node must also be on PATH because Python CDK uses jsii.

## Understand the stack before testing

Both [stack factories](../../../../examples/cloud/aws/cdk/README.md) declare one bucket with S3-managed AES256 encryption, all four public-access blocks, versioning, a TLS-deny policy, and bucket retention. No application objects are uploaded.[^s3-bucket-construct]

Retention is per resource. The generated bucket has `DeletionPolicy: Retain` and `UpdateReplacePolicy: Retain`; its separate bucket-policy resource does not. Do not infer that every associated resource or its protections survive stack deletion. `DeletionPolicy` covers stack deletion or resource removal; `UpdateReplacePolicy` controls the old physical resource during replacement.[^deletion-policy][^replacement-policy]

## Run the paired validation

From the repository root on Linux or macOS:

```bash
.venv-cdk/bin/python examples/cloud/aws/cdk/validate-lab.py --report cdk-contract-report.json
```

What it does: runs each positive stack test, synthesizes both into temporary directories, compares the complete resource maps, and submits temporary mutations to the actual assertions in both languages.

On Windows PowerShell:

```powershell
.venv-cdk/Scripts/python.exe examples/cloud/aws/cdk/validate-lab.py --report cdk-contract-report.json
```

What it does: runs the same exercise with the Windows virtual environment. Allow time for the jsii subprocess to start; the runner bounds each subprocess at ten minutes.

Expected result: exit zero, `equivalent_resources: true`, three accepted positive fixtures and sixteen rejected mutations in each language, `malformed_input_fails: true`, and `temporary_directory_removed: true`. Read the [assertion explanation](assertions-and-ci.md) for what each mutation means and why narrowing a TLS deny matters.

The language-specific commands still work independently:

```bash
pnpm --dir examples/cloud/aws/cdk/typescript test
pnpm --dir examples/cloud/aws/cdk/typescript synth
```

What it does: runs the TypeScript positive contract and writes its local `cdk.out` assembly. From the Python example directory, `python test_stack.py` and `python app.py` provide the corresponding positive check and synthesis using the configured interpreter.

## Diagnose and clean up

If `tsx` is missing, repeat the frozen installation rather than using an unrelated global copy. If Python cannot import `aws_cdk`, check the interpreter used for installation and execution. If Node is missing, jsii cannot run. A failing mutation or language comparison is a regression to investigate, not an instruction to deploy.

The paired runner removes its own temporary directory even on failure. The optional JSON report and installed dependencies remain. Remove only the generated report, `.venv-cdk`, example `node_modules`, and any `cdk.out` you created independently after confirming their paths. This lab creates no cloud resources to clean up. Real deployment and retained-resource cleanup belong to the [deployment chapter](deployment-and-troubleshooting.md).

## Evidence and limits

Official sources reviewed on 2026-12-13. Examples use aws-cdk-lib 2.275.0 and constructs 10.8.1 in both languages, tsx 4.23.15 and a committed pnpm lockfile. CDK CLI 2.1146.1 is installed by the TypeScript project, but these commands call the application's `App.synth()` directly; they do not test CLI deployment or bootstrapping. Python requirements pin direct dependencies; transitive versions remain resolver-dependent.

The original positive baseline is recorded in the [October audit](../../../../governance/archive/knowledge-base-audit.md). The [local report](../../../../examples/cloud/aws/cdk/local-contract-evidence.json) records execution on Windows with Python 3.13.17 and Node 24.24.0: matching resources, sixteen rejected mutations and three accepted fixtures per language, malformed-input failures and temporary-directory removal. Source hashes identify the tested code. No AWS resources were provisioned, and no authorization, object access, deletion or replacement drill is implied. Draft status and human ownership are unchanged.

## Related links

- [Runnable examples and regression driver](../../../../examples/cloud/aws/cdk/README.md)
- [Assertions and CI](assertions-and-ci.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^cdk-testing]: [Testing AWS CDK applications](https://docs.aws.amazon.com/cdk/v2/guide/testing.html).
[^s3-bucket-construct]: [S3 Bucket construct](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3.Bucket.html).
[^deletion-policy]: [CloudFormation DeletionPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html).
[^replacement-policy]: [CloudFormation UpdateReplacePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html).
