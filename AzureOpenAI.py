import os
from openai import AzureOpenAI

client=AzureOpenAI(

    azure_endpoint=os.environ["AZURE_OPENAI_ENVIRONMENT"]
    api_key=os.environ['AZURE_OPEN_API_KEY']
    api_version="2024-06-01"
)

response=client.chat.compeletions.create(

    model="my-gpt-deployment"
    messages=[
        {"role":"system","content":"You are a support assistant."},
        {"role":"user", "content":"How long do refunds take?"},
    ],
    temparature=0,
)
print(response.choices[0].message.content)

###  AWS Bedrock######

import boto3

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")   # uses IAM credentials

response = bedrock.converse(
    modelId="REPLACE-with-a-model-id-you-have-access-to",
    system=[{"text": "You are a support assistant."}],
    messages=[{"role": "user", "content": [{"text": "How long do refunds take?"}]}],
    inferenceConfig={"temperature": 0, "maxTokens": 300},
)
print(response["output"]["message"]["content"][0]["text"])