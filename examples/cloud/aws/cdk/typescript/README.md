# TypeScript CDK lab

Use Node 24 and pnpm. Use pnpm 11.25.0. Run `pnpm install --frozen-lockfile --ignore-scripts`, `pnpm test`, and `pnpm synth`. The test calls the shared [contract](contract.ts); the parent driver supplies temporary regression fixtures. Deployment is optional and described in the parent series.

Run the identity demonstration from the repository root:

```bash
pnpm --dir examples/cloud/aws/cdk/typescript exec tsx identity-lab.ts
```

What it does: synthesizes five temporary variants and compares resource identity while reusing the existing security contract. Seven checks cover repeat synthesis, renamed/moved IDs, the `Default` wrapper, per-resource retention and cleanup. It makes no AWS account calls and is also run by the active CDK workflow. See the [explanation](../../../../../knowledge/cloud/aws/cdk/apps-stacks-and-constructs.md).

[Back to examples](../README.md) | [Back to series](../../../../../knowledge/cloud/aws/cdk/index.md) | [Back to root](../../../../../README.md)
