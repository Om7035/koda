from koda.encoder import encode
from koda.decoder import decode
from koda.schema import Schema, Field


def test_roundtrip():
    schema = Schema("user", [
        Field("id"),
        Field("name"),
        Field("email", optional=True),
        Field("age"),
        Field("active", default="true")
    ])

    data = [
        {"id": "1", "name": "Alice", "email": "a@test.com", "age": "25"},
        {"id": "2", "name": "Bob", "age": "30"}
    ]

    koda_str = encode(data, schema)
    decoded = decode(koda_str)

    assert len(decoded) == 2
    assert decoded[0]["name"] == "Alice"
    assert decoded[1]["name"] == "Bob"

if __name__ == "__main__":
    test_roundtrip()
    print("Roundtrip test passed!")
