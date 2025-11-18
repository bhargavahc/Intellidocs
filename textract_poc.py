import boto3

# Set the AWS region
aws_region = 'US East (N. Virginia) us-east-1'  # Replace with your actual AWS region
boto3.setup_default_session(region_name=aws_region)

def start_text_detection(bucket, document_key):
    textract = boto3.client('textract')

    response = textract.start_document_text_detection(
        DocumentLocation={'S3Object': {'Bucket': bucket, 'Name': document_key}}
    )

    return response['JobId']

def get_text_detection_results(job_id):
    textract = boto3.client('textract')

    response = textract.get_document_text_detection(JobId=job_id)

    return response

def main():
    # Replace 'your-aws-region' with your actual AWS region
    boto3.setup_default_session(region_name='your-aws-region')

    # Replace 'your-s3-bucket' and 'your-document-key' with your actual S3 bucket and document key
    bucket_name = 'edm-service-10322'
    document_key = 'cl9s5shew0001aqhhfbf09r1h/cl9wj0fxz0001b0hh30z68wue/AAA.jpg'

    # Step 1: Start Text Detection Job
    job_id = start_text_detection(bucket_name, document_key)
    print(f"Text detection job started. Job ID: {job_id}")

    # Step 2: Wait for the job to complete (You may want to implement a more robust waiting mechanism)
    print("Waiting for text detection job to complete...")
    waiter = boto3.client('textract').get_waiter('document_text_detection_complete')
    waiter.wait(JobId=job_id)

    # Step 3: Get Text Detection Results
    results = get_text_detection_results(job_id)
    print("Text detection results:")
    print(results)

if __name__ == "__main__":
    main()
