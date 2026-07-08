# RAG Knowledge Assistant

## Purpose

This is a lightweight AI Product Management demo showing how a Retrieval-Augmented Generation system can help users search trusted product or operations knowledge.

The goal is not to build a production-grade AI system. The goal is to demonstrate practical understanding of how a RAG workflow works from a Product Manager's perspective.

---

## What Problem This Solves

In B2B SaaS, fintech, payments, fleet operations, and enterprise platforms, users often need answers from scattered internal knowledge sources such as:

- PRDs
- SOPs
- Payment workflow documents
- Refund rules
- Reconciliation notes
- Customer support playbooks
- Fleet operations guides
- Dashboard definitions
- Integration documentation

A normal chatbot may answer from general knowledge and hallucinate.

A RAG assistant improves trust by retrieving relevant source content first, then generating an answer based on that context.

---

## Example Use Case

A finance operations user asks:

> Why is this refund still pending?

The assistant retrieves relevant knowledge from refund rules, payment gateway status definitions, and reconciliation workflows before generating a response.

---

## RAG Workflow

```text
User Question
↓
Retrieve relevant documents
↓
Select top matching context
↓
Generate grounded answer
↓
Show answer with source context
↓
Route low-confidence answers to human review
```

---

## Files In This Demo

| File                     | Purpose                                           |
| ------------------------ | ------------------------------------------------- |
| sample_knowledge_base.md | Mock internal knowledge base                      |
| sample_user_questions.md | Example user questions                            |
| rag_demo.py              | Simple Python demo for retrieval-style matching   |
| evaluation_notes.md      | How to evaluate answer quality                    |
| product_notes.md         | Product requirements, risks, and roadmap thinking |

---

## Product Manager Learning

This demo shows how I think about:

* Retrieval before generation
* Source-backed answers
* Reducing hallucination risk
* Confidence and fallback flows
* AI usage in enterprise workflows
* Human-in-the-loop review
* AI evaluation criteria
* MVP vs production scope

---

## MVP Scope

### In Scope

* Search a small mock knowledge base
* Retrieve relevant text using keyword similarity
* Return a grounded answer template
* Show which source was used
* Identify when no confident answer is found

### Out of Scope

* Production vector database
* Real customer data
* Private company data
* Model fine-tuning
* Auth and role-based access
* Live LLM API calls

---

## Future Enhancements

* Add embeddings-based retrieval
* Add vector database
* Add source citations
* Add role-based access
* Add feedback loop
* Add AI eval scoring
* Add dashboard for failed questions
* Add human review queue
