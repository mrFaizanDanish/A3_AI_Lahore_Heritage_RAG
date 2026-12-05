import sys
import textwrap

from ingest import get_collection, load_model

TOP_K = 3

model = load_model()
collection = get_collection()

if collection.count_documents({}, upper_bound=1000) == 0:
    sys.exit("The collection is empty. Run python ingest.py first.")


def retrieve(question, top_k=TOP_K):
    question_vector = model.encode(question).tolist()
    cursor = collection.find(
        {},
        sort={"$vector": question_vector},
        limit=top_k,
        projection={"text": True, "source": True, "chunk_index": True},
        include_similarity=True,
    )
    return [
        {
            "text": doc["text"],
            "source": doc["source"],
            "chunk_index": doc.get("chunk_index"),
            "similarity": doc["$similarity"],
        }
        for doc in cursor
    ]


def print_results(question, results):
    print("=" * 80)
    print(f"Question: {question}")
    print("=" * 80)
    for rank, result in enumerate(results, start=1):
        print(f"\nResult {rank} | Source: {result['source']} "
              f"| Chunk: {result['chunk_index']} "
              f"| Similarity: {result['similarity']:.4f}")
        print("-" * 80)
        print(textwrap.fill(result["text"], width=80))
    print()


def main():
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:]).strip()
        print_results(question, retrieve(question))
        return

    print("Lahore Heritage Guide - retrieval test. Type 'exit' to quit.")
    while True:
        question = input("\nAsk a question: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            print("Please type a question.")
            continue
        print_results(question, retrieve(question))


if __name__ == "__main__":
    main()
