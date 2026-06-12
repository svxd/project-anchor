# Project Anchor

Project Anchor is a personal finance analytics assistant.

The goal of the project is to turn raw transaction exports from apps and banks into a clean, normalized transaction dataset, financial summaries, and later AI-powered insights.

## Current focus

Sprint 2: Financial Data Foundation.

Current goals:

- define canonical transaction schema;
- parse 1Money CSV exports;
- add one bank CSV parser later;
- normalize transaction categories;
- build monthly and category summaries;
- prepare the foundation for a future AI finance assistant.

## Planned features

- CSV parsers for multiple sources;
- transaction cleaning and normalization;
- financial summaries;
- basic rule-based insights;
- SQL/data pipeline layer;
- FastAPI service;
- LLM-powered financial summary;
- simple web UI.

## Project structure

```text
project-anchor/
├── data/
│   ├── raw/
│   └── samples/
├── notebooks/
├── src/
│   └── project_anchor/
├── tests/
├── README.md
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml
