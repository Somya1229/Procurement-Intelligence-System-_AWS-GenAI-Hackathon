import boto3

bedrock = boto3.client("bedrock-agent-runtime", region_name="us-east-1")
knowledge_base_id = "1NJ7FLU8VT"  
def ask_knowledge_base(question):
    response = bedrock.retrieve_and_generate(
        input={ "text": question },
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": knowledge_base_id
            }
        }
    )
    return response["output"]["text"]
