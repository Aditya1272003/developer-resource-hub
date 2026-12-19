# RAG Basics — Retrieval-Augmented Generation

> RAG lets an AI model answer from your documents: first retrieve relevant passages, then generate an answer grounded in them.
> **Difficulty:** Intermediate | **Time:** ~60 minutes | **Prerequisites:** basic Python, what an API key is

## 1. Introduction — what is it?
A large language model knows its training data, not your shop policy or course notes. RAG searches your data at question time and puts the best passages into the prompt, so answers use your facts.

## 2. Purpose — why does it exist?
Cheaper and fresher than fine-tuning: update the documents, not the model. Answers can cite sources, which builds trust.

## 3. Real-world applications
Support chatbots over help centres, IELTS tutor over lesson notes, internal search over company documents, product Q&A.

## 4. How it works
Indexing: split documents into chunks, embed each chunk into a vector (numbers capturing meaning), store in a vector database. Query: embed the question, find nearest chunks, send chunks + question to the model, return answer with citations.

## 5. Architecture
Documents → loader → splitter → embeddings → vector store. Question → retriever → prompt builder → LLM → answer + sources. Add evaluation: measure whether retrieved chunks actually contain the answer.

## 6. Popular tools
| Tool | What it does | Link |
|---|---|---|
| LangChain | RAG building blocks and guides | [LangChain RAG docs](https://docs.langchain.com/oss/python/deepagents/rag) |

## 7. Implementation
Start small: 20 documents, chunk ~500 tokens with overlap, top-k = 4, force citations, log unanswered questions, improve chunking before changing models.

## 8. Code example
```python
# Toy retriever: keyword overlap, no external services.
# Real systems replace score() with vector similarity.
docs = [
    "Emergency fund: start with 1000 rupees, build one month of expenses.",
    "Present simple: he goes, she speaks. Add s with he/she/it.",
]
def retrieve(question, k=1):
    q = set(question.lower().split())
    ranked = sorted(docs, key=lambda d: len(q & set(d.lower().split())), reverse=True)
    return ranked[:k]
print(retrieve("how to start an emergency fund"))
```
Run with `python3` — prints the finance document. The tested version lives in `code-snippets/python/utilities.py`.

## 9. Best practices
Cite sources, show 'I don't know' when retrieval is weak, evaluate with real questions, keep documents current, chunk by meaning not just length.

## 10. Common mistakes
Huge chunks, no evaluation, trusting answers without citations, indexing private data into a public bot, blaming the model for bad retrieval.

## 11. Security considerations
Access-control documents before indexing; a retriever must never surface data the asker cannot see. Treat retrieved text as untrusted (prompt injection via documents).

## 12. Performance considerations
Cache embeddings, use hybrid keyword+vector search, re-rank top results, stream answers, watch token cost per query.

## 13. Project ideas
- **Beginner:** Q&A over your own notes with citations.
- **Intermediate:** support bot over a help centre with unanswered-question log.
- **Advanced:** multi-source RAG with access control and evaluation dashboard.

## 14. Learning resources
- [LangChain RAG documentation](https://docs.langchain.com/oss/python/deepagents/rag) — patterns and end-to-end example.

## 15. Further reading
- [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) — AI model tutorials.
- [REST APIs](../../technology/backend/rest-apis.md) — serving your RAG bot.
