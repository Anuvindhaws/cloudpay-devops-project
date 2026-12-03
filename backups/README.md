\# CloudPay Kubernetes Backup and Recovery



\## Overview

Implemented Kubernetes resource backup and recovery for the CloudPay application.



\## Backup Resources

\- Deployment: `cloudpay-deployment`

\- Service: `cloudpay-service`

\- Horizontal Pod Autoscaler: `cloudpay-hpa`



\## Backup Commands

```powershell

kubectl get deployment cloudpay-deployment -n cloudpay-helm -o yaml > .\\backups\\deployment-backup.yaml

kubectl get service cloudpay-service -n cloudpay-helm -o yaml > .\\backups\\service-backup.yaml

kubectl get hpa cloudpay-hpa -n cloudpay-helm -o yaml > .\\backups\\hpa-backup.yaml

```



\## Recovery Demonstration

1\. Deleted the CloudPay Kubernetes Service.

2\. Restored the Service using the saved YAML configuration.

3\. Verified that the Service was recreated successfully.

4\. Verified Deployment, Pods, HPA, and Service health.



\## Outcome

Successfully demonstrated Kubernetes configuration backup and resource recovery using kubectl.



\*\*Note:\*\* This procedure backs up Kubernetes resource configurations, not persistent application data or the entire cluster.



