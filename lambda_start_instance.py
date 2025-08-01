import boto3

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')
    instance_ids = ['i-08a9b2af9e8895140']  # Replace with your instance ID
    ec2.start_instances(InstanceIds=instance_ids)
    print(f"Starting instance: {instance_ids}")
