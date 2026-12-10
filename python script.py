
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

imoprt boto3
import json

REGION = "ap-south-1"
TAG_KEY = "Environment"
TAG_VALUE = "dev"
HOURS_PER_MONTH = 730

ec2 = boto3.client("ec2", region_name=REGION)
pricing = boto3.client("pricing", region_name="ap-south-1")


def get_hourly_price(instance_type):
    response = pricing.get_products(
        ServiceCode="AmazonEC2",
        Filters=[
            {"Type": "TERM_MATCH", "Field": "location",
             "Value": "Asia Pacific (Mumbai)"},
            {"Type": "TERM_MATCH", "Field": "instanceType",
             "Value": instance_type},
            {"Type": "TERM_MATCH", "Field": "operatingSystem",
             "Value": "Linux"},
            {"Type": "TERM_MATCH", "Field": "tenancy",
             "Value": "Shared"},
            {"Type": "TERM_MATCH", "Field": "preInstalledSw",
             "Value": "NA"},
            {"Type": "TERM_MATCH", "Field": "capacitystatus",
             "Value": "Used"},
            {"Type": "TERM_MATCH", "Field": "licenseModel",
             "Value": "No License required"}
        ],
        MaxResults=100
    )

    for item in response["PriceList"]:
        product = json.loads(item)
        terms = product.get("terms", {}).get("OnDemand", {})

        for term in terms.values():
            for dimension in term["priceDimensions"].values():
                if dimension["unit"] == "Hrs":
                    return float(
                        dimension["pricePerUnit"]["USD"]
                    )

    return None


response = ec2.describe_instances(
    Filters=[
        {"Name": "instance-state-name", "Values": ["running"]}
    ]
)

total_hourly = 0
total_instances = 0

print("RUNNING DEV INSTANCES")
print("---------------------")

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:

        tags = {
            tag["Key"]: tag["Value"]
            for tag in instance.get("Tags", [])
        }

        if tags.get(TAG_KEY) == TAG_VALUE:

            instance_type = instance["InstanceType"]
            price = get_hourly_price(instance_type)

            print("Instance ID:", instance["InstanceId"])
            print("Instance Type:", instance_type)

            if price is not None:
                monthly = price * HOURS_PER_MONTH
                print("Hourly Cost: $", round(price, 4))
                print("Monthly Estimate: $", round(monthly, 2))
                total_hourly += price
            else:
                print("Price not found")

            total_instances += 1
            print("---------------------")

print("TOTAL DEV INSTANCES:", total_instances)
print("TOTAL HOURLY COST: $", round(total_hourly, 4))
print("MONTHLY ESTIMATE: $", round(
    total_hourly * HOURS_PER_MONTH, 2
))
print("Estimate excludes storage, data transfer and taxes.")

        print("Instance ID:", instance_id)
        print("Instance Type:", instance_type)

print("---------------------")
print("Total Running Instances:", count)
print("Cost estimate: Check AWS Pricing Calculator")
