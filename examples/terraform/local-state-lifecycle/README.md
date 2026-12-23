# Terraform local state lifecycle

Use this directory for the local Terraform exercise and its support files.

## Tutorial

- [Local state lifecycle](../../../knowledge/terraform/local-state-lifecycle.md) - Initialize, validate,
  plan, apply, inspect, change, and destroy local Terraform state safely.

## Support files

- [main.tf](main.tf) - Uses `terraform_data` so the exercise creates no cloud resources.
- [.gitignore](.gitignore) - Excludes state, plans, cache, and override files.
- [validate-lab.py](validate-lab.py) runs the exercise in a temporary copy.
  It checks create and update behavior, plan exit status, rejection of a
  saved plan after an intervening apply, and cleanup. The stale-plan check
  also compares local state before and after the rejected apply.

Continue from the [local Kubernetes walkthrough](../../../knowledge/cross-topic-guides/local-deployment-learning-path.md) after cleaning up its cluster. The two exercises manage separate targets; this Terraform state does not own Kubernetes resources.

[Back to Terraform examples](../README.md) | [Back to Terraform index](../../../knowledge/terraform/index.md) | [Back to knowledge index](../../../knowledge/index.md)
