import json

def encode(records, schema):
    lines = []

    # Header
    lines.append("KODA/1")

    # META
    lines.append("\n@META")
    lines.append(f"schemas:{schema.name}")
    lines.append(f"counts:{schema.name}={len(schema.fields)}")

    # SCHEMA
    lines.append("\n@SCHEMA")
    field_defs = []
    for f in schema.fields:
        s = f.name
        if f.optional:
            s += "?"
        if f.default is not None:
            s += f"={f.default}"
        if f.ref:
            s += f"->{f.ref}"
        field_defs.append(s)
    lines.append(f"{schema.name}:" + " ".join(field_defs))

    # DATA
    lines.append(f"\n@DATA:{schema.name}")

    for record in records:
        row = []
        for f in schema.fields:
            value = record.get(f.name)

            if value is None:
                if f.default is not None:
                    row.append("_")
                else:
                    row.append("~")
            else:
                val = str(value).replace("|", "\\|")
                row.append(val)

        lines.append("|".join(row))

    return "\n".join(lines)


def from_json(json_data, schema):
    if isinstance(json_data, str):
        json_data = json.loads(json_data)
    return encode(json_data, schema)
