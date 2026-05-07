import numpy as np
import faiss
from openai import OpenAI

client = OpenAI(api_key="YOUR API KEY")

# FAISS setup
dimension = 1536
index = faiss.IndexFlatL2(dimension)

# Store text separately
past_deals = []


def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding, dtype="float32")


def add_deal(text):
    emb = get_embedding(text)
    index.add(np.array([emb]))
    past_deals.append(text)


def retrieve_similar(query_embedding, k=3):
    if len(past_deals) == 0:
        return []

    D, I = index.search(np.array([query_embedding]), k)

    results = []
    for i in I[0]:
        if i < len(past_deals):
            results.append(past_deals[i])

    return results


def analyze_deal(new_deal):
    query_embedding = get_embedding(new_deal)
    similar_deals = retrieve_similar(query_embedding)

    context = "\n".join(similar_deals)

    messages = [
        {
            "role": "system",
            "content": "You are an experienced business analyst evaluating deals."
        },
        {
            "role": "user",
            "content": f"""
            New Deal:
            {new_deal}

            Similar Past Deals:
            {context}

            Analyze and return:

            deal_strength:
            key_risks:
            opportunities:
            strategy:

            Keep it structured and concise.
            """
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.3
    )

    result = response.choices[0].message.content

    # store AFTER analysis
    add_deal(new_deal)

    return result