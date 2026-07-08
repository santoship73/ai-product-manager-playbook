"""
RAG Knowledge Assistant - Lightweight Demo

This is a simple product-oriented demo of retrieval-style answering.
It does not use a live LLM or vector database.

Purpose:
- Show how a RAG system retrieves relevant context before answering.
- Demonstrate source-backed response thinking.
- Keep sensitive workflows human-reviewed when confidence is low.
"""

from typing import List, Dict


KNOWLEDGE_BASE: List[Dict[str, str]] = [
    {
        "title": "Refund Status Rules",
        "content": (
            "A refund can be Initiated, Processing, Settled, Failed, or Pending Review. "
            "Refunds should not be marked as completed unless the payment gateway confirms settlement."
        ),
    },
    {
        "title": "Payment Failure Reasons",
        "content": (
            "Common payment failure reasons include gateway timeout, insufficient balance, bank decline, "
            "duplicate transaction attempt, invalid payment instrument, network failure, and risk or fraud block."
        ),
    },
    {
        "title": "Reconciliation Exception Rules",
        "content": (
            "A reconciliation exception occurs when payment, refund, settlement, or ledger data does not match. "
            "Common causes include amount mismatch, missing settlement, duplicate transaction, refund initiated but not settled, "
            "gateway success with internal failure, or internal success with gateway failure."
        ),
    },
    {
        "title": "Fleet Operations Knowledge",
        "content": (
            "Vehicle deployment can be delayed due to rider onboarding pending, KYC verification pending, "
            "vehicle not ready, hub inventory mismatch, payment deposit pending, agreement not completed, or maintenance issues."
        ),
    },
    {
        "title": "Dashboard Metrics",
        "content": (
            "Important metrics include exception aging, refund closure time, payment failure rate, reconciliation match rate, "
            "human override rate, AI suggestion acceptance rate, low-confidence answer rate, and escalation rate."
        ),
    },
]


def tokenize(text: str) -> set:
    """Simple tokenizer for demo purposes."""
    return set(text.lower().replace("?", "").replace(",", "").replace(".", "").split())


def retrieve_context(question: str, knowledge_base: List[Dict[str, str]]) -> Dict[str, str]:
    """
    Retrieves the most relevant knowledge base entry using simple keyword overlap.

    In a production RAG system, this would likely use:
    - embeddings
    - vector search
    - top-k retrieval
    - reranking
    - permissions filtering
    """
    question_tokens = tokenize(question)

    best_match = None
    best_score = 0

    for document in knowledge_base:
        document_tokens = tokenize(document["title"] + " " + document["content"])
        score = len(question_tokens.intersection(document_tokens))

        if score > best_score:
            best_score = score
            best_match = document

    if best_match is None or best_score == 0:
        return {
            "title": "No confident source found",
            "content": "No relevant source was found. Route this question to human review.",
            "score": "0",
        }

    best_match = best_match.copy()
    best_match["score"] = str(best_score)
    return best_match


def generate_answer(question: str, context: Dict[str, str]) -> str:
    """
    Generates a grounded answer using retrieved context.

    In production, this step may call an LLM with:
    - user question
    - retrieved context
    - answer format
    - safety instructions
    - role-based constraints
    """
    if context["title"] == "No confident source found":
        return (
            "I could not find a confident answer from the available knowledge base. "
            "This should be routed to human review."
        )

    return (
        f"Based on the source '{context['title']}', here is the relevant guidance:\n\n"
        f"{context['content']}\n\n"
        "Recommendation: Use this as source-backed guidance. "
        "For sensitive financial or compliance-related actions, keep human review in the loop."
    )


def ask_assistant(question: str) -> None:
    """Runs the lightweight RAG demo."""
    context = retrieve_context(question, KNOWLEDGE_BASE)
    answer = generate_answer(question, context)

    print("User Question:")
    print(question)
    print("\nRetrieved Source:")
    print(context["title"])
    print("\nRetrieval Score:")
    print(context["score"])
    print("\nAssistant Answer:")
    print(answer)


if __name__ == "__main__":
    sample_questions = [
        "Why is this refund still pending?",
        "What causes a reconciliation exception?",
        "Why can a vehicle deployment be delayed?",
        "Which metrics should be tracked for AI workflows?",
        "Can AI approve a refund automatically?",
    ]

    for question in sample_questions:
        print("=" * 80)
        ask_assistant(question)
        print()
