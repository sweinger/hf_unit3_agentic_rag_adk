import pandas as pd
import numpy as np
from rank_bm25 import BM25Okapi

guest_dataset = pd.read_parquet("hf://datasets/agents-course/unit3-invitees/data/train-00000-of-00001.parquet")
docs = [guest[1].to_dict() for guest in guest_dataset.iterrows()]
tokenized_corpus = [" ".join(doc.values()).lower().split() for doc in docs]
bm25 = BM25Okapi(tokenized_corpus)

def guest_info_tool(query: str) -> str:
    
    tokenized_query = query.lower().split()
    doc_scores = bm25.get_scores(tokenized_query)
    top = np.argsort(doc_scores)[::-1][:1]
    results = [docs[i] for i in top if doc_scores[i] > 0.5]

    if results:
        return "\n".join([f"{k}: {v}" for k, v in results[0].items() if k != "score"])
    else:
        return "No matching guest information found."
