# TICKET PILOT — Customer Support Copilot

TicketPilot helps small support teams sort incoming tickets, estimate priority, and draft a response for agent review.

## Features
- Categorize billing, account, delivery, technical, and general requests.
- Estimate priority using impact and urgency language.
- Draft a reply without inventing refunds, timelines, or account facts.
- Produce a compact JSON record for a helpdesk workflow.

## Run
```bash
python -m unittest discover -s tests -v
python main.py triage samples/ticket.txt
python main.py reply samples/ticket.txt --ai
```
Set `AI_API_KEY` (optionally `AI_API_BASE_URL`, `AI_MODEL`) for model-generated reply drafts. Replies are drafts requiring human approval. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
