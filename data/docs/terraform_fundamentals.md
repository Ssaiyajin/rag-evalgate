
# Terraform Fundamentals

## 1. What Is Terraform?

Terraform is an infrastructure-as-code (IaC) tool developed by HashiCorp.

It allows infrastructure to be defined, provisioned, and managed using configuration files.

Terraform supports multiple infrastructure providers, including AWS, Azure, and Google Cloud.

## 2. Declarative Configuration

Terraform uses a declarative approach.

Instead of describing every command required to create infrastructure, users define the desired infrastructure state.

Terraform determines the actions required to move the existing infrastructure toward the declared configuration.

Terraform configuration files typically use the HashiCorp Configuration Language (HCL).

## 3. Providers

Providers are plugins that allow Terraform to interact with infrastructure platforms and services.

A provider defines resources and data sources that Terraform can manage or retrieve.

Example:

```hcl
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "eu-central-1"
}
```

Provider versions can be constrained to maintain predictable behavior.

## 4. Resources

Resources represent infrastructure objects managed by Terraform.

Examples include:
- Virtual machines.
- Networks.
- Storage buckets.
- Databases.
- Security groups.

Example:

```hcl
resource "aws_s3_bucket" "example" {
  bucket = "my-example-bucket"
}
```

The resource type identifies the provider resource, while the local name identifies it within the Terraform configuration.

## 5. Terraform Workflow

The common Terraform workflow consists of:

- `terraform init`: initializes the working directory and downloads required providers and modules.
- `terraform fmt`: formats configuration files.
- `terraform validate`: checks configuration syntax and internal consistency.
- `terraform plan`: previews proposed infrastructure changes.
- `terraform apply`: executes the planned changes.
- `terraform destroy`: removes infrastructure managed by the configuration.

A plan should be reviewed before applying infrastructure changes.

## 6. State Management

Terraform state records the relationship between configuration and real infrastructure resources.

By default, Terraform stores state locally in a `terraform.tfstate` file.

State helps Terraform determine which resources need to be created, updated, or deleted.

For team environments, remote state storage is commonly used.

State files can contain sensitive information and must be protected.

## 7. Remote State and State Locking

Remote backends store Terraform state outside the local working directory.

They allow multiple users or automation systems to access shared state.

State locking prevents concurrent operations from modifying the same state simultaneously when the backend supports locking.

For example, an S3 backend can store state in an AWS S3 bucket. Locking configuration depends on the chosen backend and Terraform version.

## 8. Variables and Outputs

Input variables make Terraform configurations reusable and configurable.

Output values expose information about resources created or managed by Terraform.

Example:

```hcl
variable "instance_type" {
  type    = string
  default = "t3.micro"
}

output "bucket_name" {
  value = aws_s3_bucket.example.bucket
}
```

Sensitive variables and outputs should be handled carefully. Marking a value as sensitive limits display but does not automatically encrypt every place where it is stored.

## 9. Modules

Modules are reusable collections of Terraform configuration files.

The root module is the working directory where Terraform commands are executed.

Child modules can be called from other modules to organize and reuse infrastructure definitions.

Modules help reduce duplication and improve maintainability.

## 10. Dependency Management

Terraform automatically builds a dependency graph from references between resources.

It uses this graph to determine the order in which resources should be created, updated, or destroyed.

The `depends_on` argument can define explicit dependencies when Terraform cannot infer them automatically.

## 11. Common Terraform Practices

- Pin provider versions to improve reproducibility.
- Review plans before applying changes.
- Protect state files and credentials.
- Use remote state for collaborative environments.
- Keep secrets out of source control.
- Use reusable modules for repeated infrastructure patterns.
- Run formatting and validation checks in CI pipelines.

## Sources

- https://developer.hashicorp.com/terraform/intro
- https://developer.hashicorp.com/terraform/language
- https://developer.hashicorp.com/terraform/cli/commands
- https://developer.hashicorp.com/terraform/language/state
- https://developer.hashicorp.com/terraform/language/backend
- https://developer.hashicorp.com/terraform/language/modules

Document type: Curated technical notes
Topic: Terraform fundamentals
