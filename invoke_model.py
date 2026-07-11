import boto3
import json
import os

# Use an environment variable to toggle local testing
is_local = os.getenv("TESTING_LOCALLY", "true").lower() == "true"

client_kwargs = {
    'service_name': 'bedrock-runtime',
    'region_name': 'us-east-1'
}

if is_local:
    client_kwargs.update({
        'endpoint_url': 'http://127.0.0.1:4566',
        'aws_access_key_id': 'test',
        'aws_secret_access_key': 'test'
    })

bedrock = boto3.client(**client_kwargs)

def invoke_model_via_ministack():
    body = {
        "prompt": "Explain the concept of 'Local-First Development'.",
        "temperature": 0.7,
        "max_gen_len": 200
    }

    print("Invoking model...")
    response = bedrock.invoke_model(
        modelId=os.getenv('MODEL_ID', 'qwen2.5:3b'),
        body=json.dumps(body),
        contentType='application/json',
        accept='application/json'
    )
    
    response_body = json.loads(response.get('body').read())
    print("Raw response body:", response_body)
    output_text = (
        response_body.get('generation')
        or response_body.get('completion')
        or response_body.get('output')
    )

    if output_text is None:
        outputs = response_body.get('outputs')
        if isinstance(outputs, list) and outputs:
            first_output = outputs[0]
            output_text = first_output.get('text') if isinstance(first_output, dict) else None

    return output_text if output_text is not None else response_body

if __name__ == "__main__":
    print(invoke_model_via_ministack())
