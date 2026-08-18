# 🛍️ ShopAssist AI

ShopAssist AI is an AI-powered shopping assistant that combines **SQL** and **Retrieval-Augmented Generation (RAG)** to answer different types of questions about an e-commerce dataset.

The system automatically routes each user question to the most appropriate agent:

- **SQL Agent** for structured questions about products, orders, customers, prices, and sales.
- **RAG Agent** for semantic questions based on customer reviews.

---
## 🖼️ Chatbot Demo

### SQL Agent

![SQL Agent](/demo/sql_agent.png)

### RAG Agent

![RAG Agent](demo/rag_agent.png)


## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Motivation](#-motivation)
- [Architecture](#-architecture)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Run the Project](#-run-the-project)

---

# 📖 Project Overview

ShopAssist AI is a conversational AI application designed to answer questions about an e-commerce dataset.

The project combines two different approaches:

- **SQL** for structured data analysis.
- **RAG** for retrieving and analyzing customer reviews.

An LLM-based router automatically determines which approach should be used depending on the user's question.

For example:

> **What are the 5 best-selling products?**

→ SQL Agent

> **What problems do customers mention about the products?**

→ RAG Agent

---

# 🎯 Motivation

E-commerce data contains different types of information.

Structured information such as products, prices, orders, and sales is well suited to relational databases and SQL.

However, customer reviews contain unstructured natural-language information that is better handled using semantic search and RAG.

The goal of this project is to combine these two approaches in a single AI assistant.

---

# 🏗️ Architecture

```text
                         User Question
                               │
                               ▼
                       ┌───────────────┐
                       │  LLM Router   │
                       └───────┬───────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ▼                             ▼
           SQL Agent                      RAG Agent
                │                             │
                ▼                             ▼
           PostgreSQL                     Qdrant
                │                             │
                └──────────────┬──────────────┘
                               │
                               ▼
                         LLM Response
                               │
                               ▼
                         Final Answer

# 📊 Dataset

The project uses an e-commerce dataset containing both **structured information** and **customer reviews**, available on [Kaggle](https://www.kaggle.com/datasets/naelaqel/synthetic-e-commerce-relational-dataset?utm_source=chatgpt.com).


The main entities are:

```text
customers
products
orders
order_items
product_reviews
```

### Structured Data

The structured part of the dataset contains information such as:

- Customers
- Products
- Prices
- Stock
- Orders
- Order items
- Quantities
- Sales

This data is used by the **SQL Agent** and stored in PostgreSQL.

### Customer Reviews

The dataset also contains textual customer reviews describing:

- Product quality
- Customer satisfaction
- Complaints
- Positive experiences
- Negative experiences

These reviews are used by the **RAG Agent**.

---

## Why This Dataset?

This dataset is particularly suitable for the project because it combines both types of information required by the architecture:

```text
Structured Data
      │
      ▼
  PostgreSQL
      │
      ▼
  SQL Agent
```

and:

```text
Unstructured Reviews
      │
      ▼
    Qdrant
      │
      ▼
   RAG Agent
```

This makes it possible to demonstrate how **SQL and RAG can complement each other** within the same AI application.

---

## Dataset Subset

A subset of the original dataset is used to keep the project lightweight and suitable for local execution.

For the RAG pipeline, **10,000 customer reviews** are selected and stored in:

```text
data/rag/product_reviews_10k.csv
```

Using a subset reduces:

- Embedding computation time
- Indexing time
- Storage requirements
- Local resource consumption

while still providing enough data to demonstrate semantic retrieval.

---

## Data Organization

```text
data/
│
├── rag/
│   └── product_reviews_10k.csv
│
└── sql/
    │
    ├── raw/
    │   ├── customers.csv
    │   ├── orders.csv
    │   ├── order_items.csv
    │   ├── products.csv
    │   └── product_reviews.csv
    │
    └── subset/
        ├── customers.csv
        ├── orders.csv
        ├── order_items.csv
        ├── products.csv
        └── product_reviews.csv
```

# 📁 Project Structure

```text
shopassist-ai/
│
├── data/
│   │
│   ├── rag/
│   │   └── product_reviews_10k.csv
│   │
│   └── sql/
│       ├── raw/
│       │   ├── customers.csv
│       │   ├── order_items.csv
│       │   ├── orders.csv
│       │   ├── product_reviews.csv
│       │   └── products.csv
│       │
│       └── subset/
│           ├── customers.csv
│           ├── order_items.csv
│           ├── orders.csv
│           ├── product_reviews.csv
│           └── products.csv
│
├── rag/
│   ├── __init__.py
│   ├── create_rag_subset.py
│   ├── index_reviews.py
│   ├── rag_agent.py
│   └── search_reviews.py
│
├── scripts/
│   └── sql/
│       ├── check_integrity.py
│       ├── create_subset.py
│       ├── create_tables.py
│       ├── load_data.py
│       └── verify_database.py
│
├── sql/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schema.py
│   ├── sql_agent.py
│   ├── sql_generator.py
│   └── sql_validator.py
│
├── tests/
│   └── test_ollama_connection.py
│
│── demo/
│   └── rag_agent.png
│   └── sql_agent.png
│
├── config.py
├── router.py
├── app.py
├── docker-compose.yml
├── requirements.txt
│
├── .env
├── .env.example
├── .gitignore
└── README.md
```

### Main Directories

- **`data/`** — Contains the raw and processed datasets used by the SQL and RAG pipelines.
- **`rag/`** — Contains the RAG pipeline, including review preprocessing, indexing, retrieval, and the RAG agent.
- **`scripts/sql/`** — Contains scripts for creating, loading, validating, and preparing the PostgreSQL database.
- **`sql/`** — Contains the SQL Agent, database connection, schema, SQL generation, and SQL validation.
- **`tests/`** — Contains tests for the project components.

### Main Files

- **`app.py`** — Main Streamlit application.
- **`router.py`** — LLM-based router that selects between the SQL and RAG agents.
- **`config.py`** — Centralized application configuration.
- **`docker-compose.yml`** — Configuration for the PostgreSQL and Qdrant services.
- **`requirements.txt`** — Python dependencies required to run the project.
- **`.env`** — Local environment variables and configuration.
- **`.env.example`** — Template for the required environment variables.
- **`.gitignore`** — Specifies files and directories excluded from Git.
- **`README.md`** — Project documentation.

# 🚀 Run the Project

## 1. Clone the repository

```bash
git clone <repository-url>
cd shopassist-ai
```

## 2. Create and activate the virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure environment variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Then configure the required values for:

- PostgreSQL
- Qdrant
- Ollama
- Qwen

## 5. Start Docker services

Start PostgreSQL and Qdrant:

```bash
docker compose up -d
```

## 6. Prepare the SQL database

Run the SQL setup scripts:

```bash
python scripts/sql/create_tables.py
python scripts/sql/load_data.py
```

Then verify the database:

```bash
python scripts/sql/verify_database.py
```

## 7. Prepare the RAG database

Create the review subset:

```bash
python rag/create_rag_subset.py
```

Then index the reviews in Qdrant:

```bash
python rag/index_reviews.py
```

## 8. Start Ollama

Make sure Ollama is running and that the required model is available:

```bash
ollama pull qwen2.5:7b-instruct
```

## 9. Launch the application

```bash
streamlit run app.py
```

The application will then be available through the URL displayed by Streamlit.

## 🔄 Quick Summary

```text
Clone repository
       ↓
Create virtual environment
       ↓
Install dependencies
       ↓
Configure .env
       ↓
Start Docker
       ↓
Prepare PostgreSQL
       ↓
Index reviews in Qdrant
       ↓
Start Ollama + Qwen
       ↓
streamlit run app.py
```