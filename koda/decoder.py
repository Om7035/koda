def decode(koda_string):
    lines = [l.strip() for l in koda_string.splitlines() if l.strip()]

    if not lines or lines[0] != "KODA/1":
        raise ValueError("Invalid KODA header")

    schema = None
    data_started = False
    records = []

    for line in lines:
        if line.startswith("@SCHEMA"):
            continue

        elif ":" in line and not line.startswith("@") and not data_started:
            # schema line
            name, fields_str = line.split(":", 1)
            fields = []
            for f in fields_str.split():
                # Extract field name before any modifiers (?, =, ->)
                field_name = f.split("?")[0].split("=")[0].split("->")[0]
                fields.append(field_name)
            schema = (name, fields)

        elif line.startswith("@DATA"):
            data_started = True

        elif data_started:
            parts = line.split("|")
            record = {}
            if not schema:
                continue
                
            for i, val in enumerate(parts):
                if i >= len(schema[1]):
                    break
                field = schema[1][i]

                if val == "~":
                    record[field] = None
                elif val == "_":
                    record[field] = None  # simplify for now
                else:
                    record[field] = val.replace("\\|", "|")

            records.append(record)

    return records
