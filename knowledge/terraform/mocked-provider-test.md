---
type: How-to Guide
title: Test Terraform output logic with a mocked provider
description: Override a computed provider field and assert a deterministic module output.
tags: [terraform, testing, providers]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: mocks
    resource: https://developer.hashicorp.com/terraform/language/tests/mocking
    title: HashiCorp provider mocking
  - id: test-cli
    resource: https://developer.hashicorp.com/terraform/cli/commands/test
    title: HashiCorp terraform test command
  - id: random-id
    resource: https://registry.terraform.io/providers/hashicorp/random/3.7.2/docs/resources/id
    title: HashiCorp Random provider random_id resource
---

# Test Terraform output logic with a mocked provider

Use a mocked provider when an output depends on a computed field and your test
needs a predictable value. Terraform still uses the provider schema. The mock
supplies the computed value in the test.[^mocks]

## Define the output

Save this as `main.tf` in a new scratch directory. The Random provider exposes
the generated identifier as `hex`. The output adds a prefix.[^random-id]

```hcl
terraform {
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "3.7.2"
    }
  }
}

resource "random_id" "example" {
  byte_length = 4
}

output "label" {
  value = "build-${random_id.example.hex}"
}
```

## Set a predictable computed value

Save this as `label.tftest.hcl` in the same directory. The test supplies a fixed
suffix and checks the resulting output.[^mocks]

```hcl
mock_provider "random" {
  mock_resource "random_id" {
    defaults = {
      hex = "deadbeef"
    }
  }
}

run "formats_label" {
  assert {
    condition     = output.label == "build-deadbeef"
    error_message = "Expected the build prefix and the mock suffix."
  }
}
```

```bash
terraform init -backend=false -input=false
terraform test -no-color
```

Expect one passing test. To confirm the assertion catches a regression, change
the expected value to `"release-deadbeef"` and rerun. Terraform 1.17.1 on
Windows reported the actual and expected values and returned exit code 1.
Restore the expected build label afterward.[^test-cli]

## Choose the test boundary

The mock checks your configuration against the provider schema and the
fixture value. Use a separate integration test if you need to verify the
real provider or service behavior. Review provider mappings and credentials
before running any test suite that also uses real providers. Terraform tests
can create real resources when a run uses a real provider.[^mocks][^test-cli]

## Related links

- [Terraform](index.md)
- [Module and workspace lab](module-workspace-lab.md)
- [Provider alias lab](provider-alias-lab.md)
- [Knowledge home](../index.md)

[^mocks]: [HashiCorp provider mocking](https://developer.hashicorp.com/terraform/language/tests/mocking)
[^test-cli]: [HashiCorp terraform test command](https://developer.hashicorp.com/terraform/cli/commands/test)
[^random-id]: [HashiCorp Random provider random_id resource](https://registry.terraform.io/providers/hashicorp/random/3.7.2/docs/resources/id)
