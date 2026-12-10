
import boto3

# Connect to AWS EC2
ec2 = boto3.client('ec2', region_name='ap-south-1')

# Get running instances
response = ec2.describe_instances(
    Filters=[
        {'Name': 'instance-state-name', 'Values': ['running']},
        {'Name': 'tag:Environment', 'Values': ['dev']}
    ]
)

print("Running Dev Instances")
print("---------------------")

count = 0

for reservation in response['Reservations']:
    for instance in reservation['Instances']:
        count += 1
        instance_id = instance['InstanceId']
        instance_type = instance['InstanceType']

        print("Instance ID:", instance_id)
        print("Instance Type:", instance_type)

print("---------------------")
print("Total Running Instances:", count)
print("Cost estimate: Check AWS Pricing Calculator")