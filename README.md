# KODA

**Reduce LLM input token cost by ~40% for structured data.**

KODA (Knowledge-Oriented Data Abstraction) is a schema-first serialization format designed for LLM pipelines.  
It eliminates repeated keys in JSON, reducing token usage while preserving structure and meaning.

## What is KODA?

KODA (Knowledge-Oriented Data Abstraction) is a schema-first data format designed to reduce token usage when sending structured data to large language models (LLMs).

It works by:
- **Defining schema once**: Structure is declared at the top.
- **Encoding data positionally**: Order defines meaning, eliminating redundant keys.
- **Eliminating repeated keys**: Massive token savings for repetitive data.

KODA is commonly used in:
- RAG pipelines
- Tool calling systems
- LLM input optimization

See full specification: [docs/SPEC.md](docs/SPEC.md)

---

## Overview

Modern LLM applications frequently send structured data (RAG context, tool inputs, logs) as JSON.  
JSON is verbose: field names are repeated for every record, increasing token cost and reducing usable context.

KODA addresses this by:
- Defining structure once (schema-first)
- Encoding data positionally (no repeated keys)
- Minimizing structural tokens

The result is a more efficient transport format for LLM input.

---

## Target Use Cases

KODA is designed for:

- Retrieval-Augmented Generation (RAG) pipelines  
- Tool calling / agent workflows  
- Structured data sent to LLMs at scale  
- Systems constrained by token limits or API cost  

It is not intended as a general-purpose replacement for JSON.

---

## Token Reduction Benchmark

Measured using a `gpt-4o-mini` tokenizer on real datasets.

| Case                | JSON Tokens | KODA Tokens | Reduction |
|---------------------|-------------|-------------|----------|
| Repetitive Logs     | 3,202       | 1,233       | 61.5%    |
| GitHub Issues       | 4,137       | 2,576       | 37.7%    |
| Small Dataset       | 26          | 35          | -34.6%   |

KODA performs best on large, repetitive structured data.  
For very small datasets, schema overhead may exceed JSON.

---

## Why It Matters

- Lower LLM API costs  
- Increased effective context window  
- More efficient data transmission in pipelines  

---

## Example

### JSON

```json
[
  {"id": 1, "title": "Bug in encoder", "state": "open"},
  {"id": 2, "title": "Fix decoder regression", "state": "closed"}
]
```

### KODA

```text
KODA/1
@META
schemas:issue
counts:issue=3

@SCHEMA
issue:id title state

@DATA:issue
1|Bug in encoder|open
2|Fix decoder regression|closed
```

---

## Installation

```bash
pip install koda
```

---

## Quick Start

```python
from koda import Schema, Field, encode, decode

schema = Schema("user", [
    Field("id"),
    Field("name"),
    Field("email", optional=True),
    Field("active", default="true")
])

data = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "active": "false"}
]

koda_str = encode(data, schema)
decoded = decode(koda_str)
```

---

## Design Principles

* Schema-first: structure defined once, reused globally
* Positional encoding: eliminates repeated keys
* Deterministic parsing: no ambiguity in decoding
* Fail-fast validation: prevents silent schema drift
* Minimal core: simplicity over feature complexity

---

## When Not to Use KODA

KODA is not suitable for:

* Very small datasets (1–2 records)
* Highly irregular or deeply nested JSON
* Human-authored or manually edited data

In these cases, JSON remains the better choice.

---

## Compatibility

KODA works with standard Python dictionaries (JSON-like data).
No changes to existing data structures are required.

## FAQ

### What is KODA?
KODA is a schema-first data format that reduces token usage for structured data in LLM pipelines.

### Is KODA a JSON replacement?
No. KODA is a transport format for LLM input, not a general-purpose replacement.

### When should I use KODA?
Use it for large, repetitive structured data sent to LLMs.

### When should I NOT use KODA?
Do not use it for small datasets or human-edited files.

### How does KODA reduce tokens?
It removes repeated keys and uses positional encoding.

---

## Citation

If you use KODA, refer to:

**KODA: Knowledge-Oriented Data Abstraction**  
Schema-first format for LLM token optimization  
GitHub: [https://github.com/yourname/koda](https://github.com/yourname/koda)

---

## License

MIT