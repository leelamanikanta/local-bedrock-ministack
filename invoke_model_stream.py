import boto3
import json
import os
import sys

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

def invoke_model_via_ministack_stream():
    body = {
        "prompt": "Write a short poem about coding locally.",
        "temperature": 0.7,
        "max_gen_len": 200
    }

    print("Invoking model with streaming...")
    try:
        response = bedrock.invoke_model_with_response_stream(
            modelId=os.getenv('MODEL_ID', 'qwen2.5:3b'),
            body=json.dumps(body),
            contentType='application/json',
            accept='application/json'
        )
    except Exception as err:
        print("Streaming invocation failed, falling back to synchronous invoke_model:", err)
        response = bedrock.invoke_model(
            modelId=os.getenv('MODEL_ID', 'qwen2.5:3b'),
            body=json.dumps(body),
            contentType='application/json',
            accept='application/json'
        )
        response_body = json.loads(response.get('body').read())
        print(response_body.get('outputs', [{}])[0].get('text') if isinstance(response_body.get('outputs'), list) else response_body)
        return

    stream = response.get('body')
    if not stream:
        print("No streaming body returned; falling back to synchronous invoke_model.")
        response = bedrock.invoke_model(
            modelId=os.getenv('MODEL_ID', 'qwen3.5:4b'),
            body=json.dumps(body),
            contentType='application/json',
            accept='application/json'
        )
        response_body = json.loads(response.get('body').read())
        print(response_body.get('outputs', [{}])[0].get('text') if isinstance(response_body.get('outputs'), list) else response_body)
        return

    for event in stream:
        if isinstance(event, dict):
            chunk = event.get('chunk') or event.get('response') or event
        else:
            chunk = event

        bytes_data = None
        if isinstance(chunk, dict):
            bytes_data = chunk.get('bytes') or chunk.get('data') or chunk.get('content')
        elif isinstance(chunk, (bytes, bytearray)):
            bytes_data = chunk

        if bytes_data is None:
            print(event, end='', flush=True)
            continue

        try:
            decoded = bytes_data.decode()
        except Exception:
            continue

        try:
            chunk_obj = json.loads(decoded)
        except json.JSONDecodeError:
            print(decoded, end='', flush=True)
            continue

        text = (
            chunk_obj.get('generation')
            or chunk_obj.get('completion')
            or chunk_obj.get('output')
        )
        if text is None:
            outputs = chunk_obj.get('outputs')
            if isinstance(outputs, list) and outputs:
                first_output = outputs[0]
                if isinstance(first_output, dict):
                    text = first_output.get('text')

        if text is not None:
            print(text, end='', flush=True)
        else:
            print(decoded, end='', flush=True)
    print() # New line after stream finishes

if __name__ == "__main__":
    invoke_model_via_ministack_stream()
