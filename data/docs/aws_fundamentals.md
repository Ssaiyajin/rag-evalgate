
# AWS Fundamentals

## 1. What Is AWS?

Amazon Web Services (AWS) is a cloud computing platform that provides infrastructure and managed services.

Organizations use AWS to run applications, store data, manage networks, and deploy scalable systems without owning all underlying physical infrastructure.

AWS services are available across geographic Regions and Availability Zones.

## 2. Regions and Availability Zones

A Region is a separate geographic area containing multiple Availability Zones.

An Availability Zone consists of one or more discrete data centers with independent power, networking, and connectivity.

Deploying workloads across multiple Availability Zones can improve availability and resilience.

Not every AWS service is available in every Region.

## 3. Identity and Access Management (IAM)

AWS IAM controls authentication and authorization for AWS resources.

Important IAM concepts:

- Users: identities that can represent people or applications.
- Groups: collections of IAM users.
- Roles: identities that provide temporary credentials when assumed.
- Policies: documents defining allowed or denied actions.

The principle of least privilege means granting only the permissions required to perform a task.

Applications running on AWS should generally use IAM roles and temporary credentials instead of long-lived access keys.

## 4. Elastic Compute Cloud (EC2)

Amazon EC2 provides virtual servers called instances.

An EC2 instance has configuration attributes such as:

- Instance type.
- Amazon Machine Image (AMI).
- Storage configuration.
- Network configuration.
- Security groups.

Instance types determine compute, memory, storage, and networking characteristics.

EC2 instances can be started, stopped, rebooted, and terminated.

## 5. Simple Storage Service (S3)

Amazon S3 is an object storage service.

Data is stored as objects inside buckets.

Important concepts:

- Bucket: a container for objects.
- Object: stored data and its metadata.
- Key: the unique identifier of an object within a bucket.
- Versioning: preserves multiple versions of an object.
- Lifecycle rules: automate object transitions and expiration.

S3 bucket access should be restricted through appropriate policies and security controls.

## 6. Virtual Private Cloud (VPC)

Amazon VPC provides an isolated virtual network for AWS resources.

Important networking components include:

- Subnets: subdivisions of a VPC's IP address range.
- Route tables: determine where network traffic is directed.
- Internet gateways: enable internet connectivity for eligible resources.
- NAT gateways: allow resources in private subnets to initiate outbound internet connections.
- Security groups: stateful virtual firewalls associated with network interfaces.
- Network ACLs: stateless rules applied at the subnet level.

A public subnet typically has a route to an internet gateway. A private subnet does not provide direct inbound internet routing through an internet gateway.

## 7. Relational Database Service (RDS)

Amazon RDS is a managed relational database service.

It supports database engines such as PostgreSQL, MySQL, MariaDB, Oracle, and Microsoft SQL Server.

RDS can manage tasks such as backups, patching, monitoring, and database maintenance.

Multi-AZ deployments provide a standby database in another Availability Zone for higher availability.

## 8. CloudWatch

Amazon CloudWatch provides monitoring and observability capabilities.

It collects metrics, logs, and events from AWS resources and applications.

CloudWatch alarms can monitor metrics and initiate configured actions when thresholds are reached.

## 9. AWS Shared Responsibility Model

AWS and the customer share responsibility for security.

AWS is responsible for security of the cloud, including the underlying infrastructure.

Customers are responsible for security in the cloud, including appropriate identity permissions, data protection, and workload configuration.

The exact division of responsibility depends on the AWS service being used.

## 10. Infrastructure Automation

AWS infrastructure can be managed through several approaches:

- AWS Management Console.
- AWS Command Line Interface (CLI).
- AWS SDKs.
- AWS CloudFormation.
- Terraform with the AWS provider.

Infrastructure as code makes infrastructure definitions repeatable, reviewable, and suitable for automated deployment pipelines.

## Sources

- https://docs.aws.amazon.com/whitepapers/latest/aws-overview/
- https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
- https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html
- https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html
- https://aws.amazon.com/compliance/shared-responsibility-model/

Document type: Curated technical notes
Topic: AWS fundamentals
