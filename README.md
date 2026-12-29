# Local Amazon Bedrock with MiniStack and Ollama

![MiniStack Bedrock Local API](assets/bedrock_local_api.png)

This is a sample application demonstrating how to emulate the Amazon Bedrock Runtime API locally using [MiniStack](https://github.com/ministack) and [Ollama](https://ollama.com/).

This approach allows you to run existing `boto3` Bedrock applications against local open-source models without needing AWS credentials, cloud deployments, or incurring Bedrock API costs.

## Prerequisites

- Python 3.9+
- [Ollama Desktop Application](https://ollama.com/) (running in the background)

## Setup

1. **Clone and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Pull the local model using Ollama:**
   For this example, pull whichever model you prefer:
   ```bash
   ollama pull your-model-id
   ```
   *Make sure Ollama is running in the background (usually binds to `http://127.0.0.1:11434`).*

3. **Start MiniStack with the Proxy Configuration:**
   Open a separate terminal window and set the environment variable to route Bedrock requests to Ollama, then start `ministack`.

   *On macOS / Linux / PowerShell:*
   ```bash
   export MINISTACK_BEDROCK_PROXY_URL="http://127.0.0.1:11434"
   ministack
   ```
   *On Windows Command Prompt (CMD):*
   ```cmd
   set MINISTACK_BEDROCK_PROXY_URL=http://127.0.0.1:11434
   ministack
   ```

## Running the Examples

Ensure `ministack` is running in another terminal tab before executing these scripts.

### 1. Synchronous Invocation
To run a standard Bedrock model invocation (make sure to set `MODEL_ID` environment variable if needed):
```bash
python invoke_model.py
```

### 2. Streaming Invocation
To run a streaming model invocation:
```bash
python invoke_model_stream.py
```

## Learn More

For a full write-up on zero-cost local Bedrock testing, see:
https://stackmindset.com/articles/gen-ai/emulate-amazon-bedrock-locally-ministack-ollama/

## Going to Production

When you're ready to deploy your application to AWS, simply set the `TESTING_LOCALLY` environment variable to `false` (or remove the `endpoint_url` override in your code) and use your actual AWS credentials. Your application will communicate directly with the real Amazon Bedrock service without any code changes!

---

## Related Free Tool

Sizing local Ollama / vLLM hardware? Try the client-side [LLM GPU VRAM & KV Cache Calculator](https://stackmindset.com/tools/gpu-vram-calculator/) on [StackMindset](https://stackmindset.com/).
