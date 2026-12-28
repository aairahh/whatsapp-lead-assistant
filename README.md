# WhatsApp lead assistant

An n8n workflow that reads property enquiries, scores each buyer and prepares the right reply.

**Recording of the live workflows (57 seconds):** https://drive.google.com/file/d/1QkWl4fH8sqKmU0Cq-NaUB4GLeeg2d5Y2/view

## How it works

```mermaid
flowchart LR
    A[WhatsApp message] --> B[Skip repeats and delivery notices]
    B --> C[Read home size, budget and visit request]
    C --> D[Score the lead]
    D -->|HOT| E[Reply and alert the owner]
    D -->|WARM or COLD| F[Reply]
    D -->|STOP| G[Send nothing]
    E --> H[Save the lead]
    F --> H
    G --> H
```

Every score comes with its reasons, so the sales team can see why a lead is hot.

## Results

The live system was built at Neovra AI for a property agency in Pune. It was set up as separate n8n workflows from 8 December 2026. On 16 December the n8n dashboard showed **1,338 production runs with no failures**, 2.15 seconds on average, across the whole workspace. The CRM dashboard showed **36 leads scored** and 2 site visits.

The demo sends six test events through the workflow. One repeat and one delivery notice are dropped, and four people are saved: one HOT, one WARM, one COLD and one opted out.

## What keeps it reliable

- A message that arrives twice is handled once.
- People who opt out get no reply.
- Leads from WhatsApp, Meta forms and Google forms are turned into one format in the live system, so a new source does not change the rest.
- Follow-ups, site visits, the CRM API and error alerts run as separate workflows, so each can be changed and tested alone.

## Code

| File | What it does |
| --- | --- |
| [workflow.json](workflow.json) | The n8n workflow, ready to import |
| [lead_assistant.py](lead_assistant.py) | The same steps in Python |
| [test_lead_assistant.py](test_lead_assistant.py) | Tests |

```bash
python lead_assistant.py
python -m unittest
```

## Try it

1. In n8n, create a workflow and choose **Import from file**.
2. Select `workflow.json`.
3. Press **Execute workflow**. No account or API key is needed.

## My role

I co-founded Neovra AI and work on n8n workflows, API connections, output testing and client scoping. The live system is team work.

## Limits

- The demo uses simple rules in place of the language model, and it does not send real messages.
- This is a public rebuild with made-up data. The client's workflow and customer data stay private.
- The demo files were written with help from Claude and tested in n8n 1.123 in December 2026.
