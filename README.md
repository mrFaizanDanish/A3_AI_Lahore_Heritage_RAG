# Lahore Heritage Guide – RAG Retrieval (Assignment 03)

**The University of Lahore | Artificial Intelligence | Section 5J**

| Member | Roll No. |
|---|---|
| Faizan Danish | 70171972 |
| Fahad Hadi | 70171997 |
| Soban Anees | 70173109 |

This project builds the retrieval part of a RAG system. Five text files about heritage sites
of Lahore are split into chunks, turned into vectors with `all-MiniLM-L6-v2` and stored in
Astra DB. For any question the top 3 most relevant chunks are returned with their source file.

![System flow](screenshots/fig01_system_flow.png)

## Files

- `ingest.py` – loads, chunks, embeds and stores the documents
- `rag.py` – returns the top 3 relevant chunks for a question
- `evaluate.py` – extra: measures retrieval accuracy
- `data/` – the five text files
- `screenshots/` – all screenshots of the report
- `requirements.txt` – libraries with exact versions
- `.env.example` – template for the credentials

## Setup

1. Install the libraries: `pip install -r requirements.txt`
2. In Astra DB create a Serverless (vector) database and a collection named `course_docs`
   with 384 dimensions and cosine similarity.
3. Copy `.env.example` to `.env` and add your own endpoint and token.

## Run

```
python ingest.py
python rag.py "Who built the Badshahi Mosque?"
python evaluate.py
```

## Results

20 chunks were stored. The evaluation on 10 questions gave Top-1 accuracy 90%,
Top-3 accuracy 100% and MRR 0.933.

The real `.env` file is not uploaded.
