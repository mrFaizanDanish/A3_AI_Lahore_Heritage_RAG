# Lahore Heritage Guide - RAG Retrieval (Assignment 03)

The University of Lahore | Artificial Intelligence | Section 5J

| Member | Roll No. |
|---|---|
| Faizan Danish | 70171972 |
| Fahad Hadi | 70171997 |
| Soban Anees | 70173109 |

This project is the retrieval part of a RAG system. Five text files about Lahore heritage sites
are split into 20 chunks. The chunks are turned into 384-number vectors with all-MiniLM-L6-v2
and saved in the Astra DB collection `course_docs`. `rag.py` returns the 3 closest chunks with
their source files.

## System Flow

![System flow](screenshots/fig01_system_flow.png)

- Ingestion: text files → chunks → embeddings → Astra DB
- Retrieval: question → embedding → similarity search → top 3 chunks

## Files

| File or folder | Purpose |
|---|---|
| `ingest.py` | Loads, splits, encodes and saves the documents |
| `rag.py` | Returns the top 3 relevant chunks for a question |
| `evaluate.py` | Extra: measures retrieval accuracy |
| `data/` | The five text files |
| `screenshots/` | Screenshots used in the report |
| `requirements.txt` | Libraries with exact versions |
| `.env.example` | Template of `.env` with placeholder values |
| `.gitignore` | Files that must not be shared |

The real `.env` file is kept only on the local computer. It is not uploaded.

## Setup

1. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

2. In Astra DB create the Serverless (vector) database `rag_assignment`. In it create the
   collection `course_docs` with own vectors, 384 dimensions and cosine similarity.
3. Copy `.env.example` to `.env` and fill in the endpoint and the token.

## Run

```
python ingest.py
python rag.py "Who built the Badshahi Mosque and when?"
python rag.py
python evaluate.py
```

`python rag.py` without a question starts question mode. Type `exit` to stop.

## Results

- 20 chunks were saved. The second run inserts 0 chunks and skips 20.
- All three test questions returned chunks from the correct file:

| Question | Source file | Top score |
|---|---|---|
| Who built the Badshahi Mosque and when? | badshahi_mosque.txt | 0.8844 |
| Which gates of the Walled City are still standing? | walled_city.txt | 0.8037 |
| How many fountains are in Shalimar Gardens? | shalimar_gardens.txt | 0.8330 |

- The unrelated question "What is the capital of France?" scored only 0.5856.
- Evaluation on 10 questions: Top-1 accuracy 90%, Top-3 accuracy 100% and MRR 0.933.

## Screenshots

| File | Shows |
|---|---|
| fig01_system_flow.png | System flow of ingestion and retrieval |
| fig02_project_folder.png | The rag-assignment folder |
| fig02_data_folder.png | The data folder with the five text files |
| fig03_python_and_libraries.png | Python version and installed library versions |
| fig04_astra_database_active.png | Database rag_assignment with status Active |
| fig05_collection_384_cosine_20_records.png | Collection course_docs with 384 dimensions, cosine and 20 records |
| fig06_ingest_first_run.png | First run of ingest.py with 20 chunks inserted |
| fig07_astra_stored_records.png | Saved records in Data Explorer |
| fig08_ingest_second_run.png | Second run of ingest.py with 0 inserted and 20 skipped |
| fig09_rag_empty_collection.png | Message of rag.py when the collection is empty |
| fig10_rag_interactive_mode.png | Question mode of rag.py |
| fig11_question1_badshahi.png | Output for question 1 (Badshahi Mosque) |
| fig12_question2_walled_city.png | Output for question 2 (Walled City) |
| fig13_question3_shalimar.png | Output for question 3 (Shalimar Gardens) |
| fig14_unrelated_question.png | Output for the unrelated question |
| fig15_evaluate_results.png | Output of evaluate.py |
| fig16_github_repository.png | Public GitHub repository opened without logging in |
