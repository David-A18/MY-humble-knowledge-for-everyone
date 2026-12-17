# Synthetic secret delivery lab

A fake provider feeds real ESO reconciliation in a private kind cluster. All values are illustrative; no cloud store or real credential is used.

- [Version pins](lab-versions.json): release checksums and immutable image references.
- [Runner](validate-lab.py): pinned chart rendering, API delivery, refresh, application reload, error/recovery, target ownership and cleanup.
- [Fake store](store.yaml) and [ExternalSecret](external-secret.yaml): synthetic source and target contract.
- [Consumer](consumer.yaml) and [demo application](app.py): regular mount, environment and subPath observations without logging values.
- [Active Linux workflow](../../../../../.github/workflows/secret-delivery-lab.yml).

Follow the [tutorial](../../../../../knowledge/kubernetes/applications-and-tools/platform-tooling/secret-delivery-lab.md) for platform prerequisites and expected results. Run from the repository root:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/validate-lab.py --render-only
```

What it does: checks the chart locally with Helm/Python; it does not run reconciliation. Omit `--render-only` only in the documented disposable Docker environment to run the full cluster exercise.

The [recorded Linux run](runtime-evidence.json) passed nineteen cluster checks at the stated source revision. Its fake-provider scope does not validate real external-store identity, revocation or CSI behavior. A separate local render pass is not cluster execution. Existing local applications and shared Kubernetes contexts are outside the runner's scope.

[Back to platform tools](../../../../../knowledge/kubernetes/applications-and-tools/platform-tooling/index.md) | [Back to examples](../../../../README.md)
