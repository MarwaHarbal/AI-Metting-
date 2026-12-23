"""Run RAGAS on the synthetic meeting QA set using an explicitly configured evaluator."""

import asyncio
import json
import os
import statistics
from pathlib import Path

from openai import AsyncOpenAI
from ragas.embeddings import embedding_factory
from ragas.llms import llm_factory
from ragas.metrics.collections import AnswerRelevancy, ContextPrecision, ContextRecall, Faithfulness

from backend.app.retrieval import retrieve

DATASET = Path(__file__).parents[1] / "datasets" / "meeting_qa.jsonl"


async def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY locally before RAGAS evaluation; never commit it.")
    client = AsyncOpenAI()
    llm = llm_factory(os.getenv("RAGAS_LLM", "gpt-4o-mini"), client=client)
    embeddings = embedding_factory("openai", model="text-embedding-3-small", client=client)
    metrics = {
        "faithfulness": Faithfulness(llm=llm),
        "answer_relevancy": AnswerRelevancy(llm=llm, embeddings=embeddings),
        "context_precision": ContextPrecision(llm=llm),
        "context_recall": ContextRecall(llm=llm),
    }
    rows = [json.loads(line) for line in DATASET.read_text(encoding="utf-8").splitlines()]
    scores = {name: [] for name in metrics}
    for row in rows:
        retrieved = retrieve(row["user_input"], [
            {"meeting_id": row["meeting_id"], "text": context, "kind": "transcript"}
            for context in row["reference_contexts"]
        ])
        contexts = [item["text"] for item in retrieved]
        response = " ".join(contexts) or "Aucun passage accessible ne répond à cette question."
        for name, metric in metrics.items():
            result = await metric.ascore(
                user_input=row["user_input"], response=response,
                retrieved_contexts=contexts, reference=row["reference"],
            )
            scores[name].append(float(result.value))
    summary = {name: statistics.mean(values) for name, values in scores.items()}
    output = Path("ragas/results.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"samples": len(rows), "metrics": summary}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"samples": len(rows), "metrics": summary}, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
