# Proposed AWS Architecture

SensorOps currently runs on a local Kubernetes cluster.
This document describes a proposed migration to AWS.

| AWS Service | Responsibility |
|---|---|
| EC2 | Kubernetes worker nodes |
| EKS | Managed Kubernetes control plane |
| ECR | Container image registry |
| VPC | Isolated cloud network |
| IAM | Identity and access management |
| ELB | Incoming traffic distribution |
| CloudWatch | Application logs and monitoring |
| S3 | Long-term sensor data storage |

## Migration Plan

1. Provision a VPC and EKS cluster using Terraform.
2. Build and publish container images to ECR.
3. Configure Kubernetes to pull images from ECR.
4. Install Argo CD in the EKS cluster.
5. Deploy departmental namespaces, quotas and RBAC.
6. Configure load balancing and monitoring.
7. Replace in-memory sensor storage with persistent storage.

## Status

This architecture is proposed and has not been deployed to AWS.
