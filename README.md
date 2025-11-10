# cdk-ecs

Demo app illustrating use of CloudFormation Development Kit (CDK) to create Elastic Container Service (ECS) resources.

This app creates:

- VPC Stack
- ECS Cluster Stack
- multiple ECS Service Stacks

## Quick start

```bash
# Setup environment

$ git clone ...
$ cd cdk-ecs
$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv) $ pip install -r requirements.txt

# Deploy Stacks

$ cdk deploy --all
...

Outputs:
cdk-ecs-fargate-nginx.nginxLoadBalancerDNS19CE8D72 = cdk-e-nginx-1W4VIZUD1XMEM-1557887656.us-east-1.elb.amazonaws.com
cdk-ecs-fargate-nginx.nginxServiceURL39DAA5BC = http://cdk-e-nginx-1W4VIZUD1XMEM-1557887656.us-east-1.elb.amazonaws.com

```

## Optional

### Set key pair name to allow for SSH into EC2 nodes

```bash
$ export EC2_KEY_PAIR_NAME=<your key name>
$ cdk deploy --all
$ ssh -J <bastion_ip> <target_ip>
```

## Other commands

```bash
# Show changes to be made
$ cdk diff --all

# Show CloudFormation templates that are generated
$ cdk synth
```

## Clean up

```bash
$ cdk destroy --all
```