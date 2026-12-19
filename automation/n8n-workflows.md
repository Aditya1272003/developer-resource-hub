# n8n Workflows Basics

> n8n is a workflow automation tool: a trigger starts a chain of nodes that move and transform data between apps.
> **Difficulty:** Beginner | **Time:** ~45 minutes | **Prerequisites:** basic APIs/JSON awareness

## 1. Introduction — what is it?
You build automations visually: Schedule Trigger → HTTP Request → IF → Send Message. Each node does one job; connections pass items (JSON) between nodes.

## 2. Purpose — why does it exist?
Repetitive work — reports, reminders, lead follow-up, data sync — should run itself, with logs when it fails.

## 3. Real-world applications
Daily sales summary to WhatsApp, new-lead alerts, invoice reminders, content posting pipelines, scholarship deadline tracking.

## 4. How it works
A trigger fires (schedule, webhook, form, app event). Each node runs once per incoming item. Credentials are stored separately from workflow JSON, so workflows can be exported and shared safely.

## 5. Architecture
Trigger → transform/logic nodes → action nodes → error workflow. Self-hosted or cloud; executions are logged for debugging.

## 6. Popular tools
| Tool | What it does | Link |
|---|---|---|
| n8n docs | Official documentation source | [n8n-docs](https://github.com/n8n-io/n8n-docs) |

## 7. Implementation
Start with a manual trigger and one action. Add an error workflow before going live. Test with sample data, then publish; keep credentials out of exported JSON.

## 8. Code example
```json
{
  "name": "Daily reminder (skeleton)",
  "nodes": [
    {"name": "Every morning", "type": "n8n-nodes-base.scheduleTrigger"},
    {"name": "Build message", "type": "n8n-nodes-base.set"},
    {"name": "Send", "type": "n8n-nodes-base.httpRequest"}
  ],
  "note": "Import into n8n, then configure each node and add credentials in the UI. Never paste real keys into shared JSON."
}
```

## 9. Best practices
Name nodes by job, handle errors explicitly, idempotent actions (safe to retry), log executions, version important workflows.

## 10. Common mistakes
No error workflow, secrets inside nodes, automating a broken manual process, polling every minute when a webhook exists.

## 11. Security considerations
Least-privilege API keys, rotate credentials, restrict who can edit production workflows, review community nodes before installing.

## 12. Performance considerations
Batch items, avoid loops over thousands of rows one-by-one, watch execution quotas and API rate limits.

## 13. Project ideas
- **Beginner:** daily reminder message.
- **Intermediate:** form → sheet → WhatsApp alert pipeline.
- **Advanced:** AI summariser with human approval step.

## 14. Learning resources
- [n8n documentation](https://github.com/n8n-io/n8n-docs) — workflows, nodes, credentials.

## 15. Further reading
- [REST APIs](../technology/backend/rest-apis.md)
- [RAG basics](../artificial-intelligence/rag/rag-basics.md) — AI steps inside workflows.
