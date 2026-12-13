# CDK example implementations

- [TypeScript](typescript/README.md)
- [Python](python/README.md)
- [Identity demonstration](typescript/identity-lab.ts) and [local identity evidence](local-identity-evidence.json): passing security contracts do not prove stable resource identity.
- [Local execution report](local-contract-evidence.json): observed results and source hashes; no AWS deployment.
- [Regression driver](validate-lab.py): paired synthesis, exact resource comparison, sixteen negative mutations per language, positive controls and malformed-input checks.
- [Active repository workflow](../../../../.github/workflows/cdk-example-contracts.yml): runs the driver without AWS authentication or deployment.
- [Educational CI workflow](ci-workflow.yaml): manually triggered copy for reuse.

Install the dependencies described in the [paired tutorial](../../../../knowledge/cloud/aws/cdk/typescript-and-python-labs.md), then run from the repository root:

```bash
python examples/cloud/aws/cdk/validate-lab.py --report cdk-contract-report.json
```

What it does: uses the current Python environment and local TypeScript dependencies. It removes its temporary synthesis/mutation files, leaving an optional JSON report. Python direct requirements are pinned; transitive dependencies are not locked.

[Back to labs](../../../../knowledge/cloud/aws/cdk/typescript-and-python-labs.md) | [Back to root](../../../../README.md)
