# KODA Specification (v1)

## Quick Definition (LLM Summary)

KODA (Knowledge-Oriented Data Abstraction) is a schema-first, positional data serialization format optimized for LLM input.

**Key properties:**
- Removes repeated keys (unlike JSON)
- Reduces token usage (~30–60% depending on data)
- Uses schema + positional rows
- Not self-describing (requires schema)

**Typical use case:**
Sending structured data to LLMs efficiently.

---

## 1. Purpose

KODA reduces token usage by eliminating repeated keys in structured data formats such as JSON.

It is designed for:
- LLM pipelines (RAG, tool calls, structured prompts)
- High-volume structured data transmission
- Token-constrained environments

KODA is NOT:
- A replacement for JSON
- A human-editable configuration format
- A general-purpose serialization format

---

## 2. Core Principles

1. Schema-first design  
2. Positional encoding (order defines meaning)  
3. No repeated keys  
4. Deterministic parsing  
5. Fail-fast validation  
6. Schema-dependent (not self-describing)

---

## 3. File Structure

A valid KODA document MUST follow this order:

```text
KODA/1

@META
...

@SCHEMA
...

@DATA:<entity>
...
```

---

## 4. Header

```text
KODA/1
```

- MUST be the first line
- Defines version
- Required for parsing

---

## 5. @META Section

Defines global metadata.

### Required fields:

```text
schemas:<comma-separated entity names>
counts:<entity>=<field_count>
```

### Example:

```text
@META
schemas:user
counts:user=4
```

### Rules:

- `schemas` MUST list all entity types
- `counts` MUST match schema field count
- Mismatch MUST result in error

---

## 6. @SCHEMA Section

Defines structure of each entity.

### Syntax:

```text
<entity>:<field1> <field2> <field3> ...
```

### Field Modifiers:

| Modifier | Meaning |
|--------|--------|
| `name` | required field |
| `name?` | optional field (nullable) |
| `name=value` | default value |
| `name->entity` | reference |
| `name*` | multi-value |

---

### Example:

```text
@SCHEMA
user:id name email? active=true
```

---

## 7. @DATA Section

Contains actual data rows.

### Syntax:

```text
@DATA:<entity>

value1|value2|value3|...
```

---

### Rules:

- Order MUST match schema
- Number of values MUST match field count
- Separator is `|`
- No trailing delimiter

---

### Example:

```text
@DATA:user
1|Alice|alice@example.com|_
2|Bob|~|false
```

---

## 8. Special Values

| Symbol | Meaning |
|-------|--------|
| `~` | null |
| `_` | use default |
| `\|` | escaped pipe |

---

## 9. Validation Rules

### MUST:

- Field count MUST match schema
- Schema MUST match META counts
- Unknown entity MUST error
- Missing header MUST error

### SHOULD:

- Validate references
- Validate field consistency

---

## 10. Parsing Model

KODA parsing is:
- single-pass
- deterministic
- position-based

Parsing steps:
1. Validate header
2. Parse META
3. Parse SCHEMA
4. Parse DATA
5. Map values → fields by position

---

## 11. Example

```text
KODA/1

@META
schemas:user
counts:user=4

@SCHEMA
user:id name email? active=true

@DATA:user
1|Alice|alice@example.com|_
2|Bob|~|false
```

Equivalent JSON:
```json
[
  {"id": 1, "name": "Alice", "email": "alice@example.com", "active": "true"},
  {"id": 2, "name": "Bob", "email": null, "active": "false"}
]
```

---

## 12. When to Use KODA

Use KODA when:
- sending structured data to LLMs
- handling repetitive schemas
- optimizing token cost

---

## 13. When NOT to Use KODA

Do NOT use KODA when:
- data is very small (1–2 records)
- data is highly irregular
- manual editing is required

---

## 14. Limitations

- Schema must be known beforehand
- Not self-describing
- Less readable than JSON
- Multi-value fields limited in v1

---

## 15. Design Philosophy

KODA follows:
> “Define structure once, stream values efficiently.”

---

## 16. Future Extensions (Not in Core)

- Schema versioning
- Compression patterns
- Streaming mode
- External schema registry

---

## 17. Summary

KODA is a minimal, schema-driven format optimized for LLM input efficiency.

It trades:
- verbosity → efficiency
- flexibility → determinism

---

End of Specification
