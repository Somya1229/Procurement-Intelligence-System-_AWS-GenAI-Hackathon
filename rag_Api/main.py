from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import boto3

app = FastAPI()

# CORS config (optional but useful for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Bedrock client and KB ID
bedrock = boto3.client("bedrock-agent-runtime", region_name="us-west-2")
knowledge_base_id = "1NJ7FLU8VT"

# ✅ Define the input model
class QueryRequest(BaseModel):
    query: str

# ✅ Use the model in the endpoint
@app.post("/ask")
async def ask(data: QueryRequest):
    question = data.query

    response = bedrock.retrieve_and_generate(
        input={"text": question},
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": knowledge_base_id
            }
        }
    )
    return {
        "query": question,
        "answer": response["output"]["text"]
    }
