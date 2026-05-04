import json
import tiktoken
import os
from koda.encoder import encode
from koda.schema import Schema, Field

def run_benchmark():
    # Token counter
    enc = tiktoken.encoding_for_model("gpt-4o-mini")
    
    results = []

    # Case 1: Best Case (Repetitive structured data)
    # 100 records with same values to test repetitive structure efficiency
    best_case_records = []
    for i in range(100):
        best_case_records.append({
            "id": str(i),
            "type": "log",
            "status": "success",
            "code": "200",
            "msg": "Operation completed successfully"
        })
    best_schema = Schema("log", [
        Field("id"),
        Field("type"),
        Field("status"),
        Field("code"),
        Field("msg")
    ])
    
    koda_best = encode(best_case_records, best_schema)
    json_best = json.dumps(best_case_records)
    
    results.append({
        "case": "Best",
        "json_tokens": len(enc.encode(json_best)),
        "koda_tokens": len(enc.encode(koda_best))
    })

    # Case 2: Average Case (GitHub issues)
    if os.path.exists("issues.json"):
        with open("issues.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        avg_records = []
        for item in data:
            if not isinstance(item, dict): continue
            avg_records.append({
                "id": str(item.get("id", "")),
                "title": item.get("title", ""),
                "state": item.get("state", ""),
                "comments": str(item.get("comments", 0))
            })
        
        avg_schema = Schema("issue", [
            Field("id"),
            Field("title"),
            Field("state"),
            Field("comments")
        ])
        
        koda_avg = encode(avg_records, avg_schema)
        json_avg = json.dumps(avg_records)
        
        results.append({
            "case": "Avg",
            "json_tokens": len(enc.encode(json_avg)),
            "koda_tokens": len(enc.encode(koda_avg))
        })

    # Case 3: Worst Case (Small / Irregular)
    worst_records = [
        {"id": "1", "val": "short"},
        {"id": "2", "val": "tiny"}
    ]
    worst_schema = Schema("item", [
        Field("id"),
        Field("val")
    ])
    
    koda_worst = encode(worst_records, worst_schema)
    json_worst = json.dumps(worst_records)
    
    results.append({
        "case": "Worst",
        "json_tokens": len(enc.encode(json_worst)),
        "koda_tokens": len(enc.encode(koda_worst))
    })

    # Output results in a table
    print(f"{'Case':<10} {'JSON':<10} {'KODA':<10} {'Reduction':<10}")
    print("-" * 45)
    for res in results:
        red = (1 - res['koda_tokens'] / res['json_tokens']) * 100
        print(f"{res['case']:<10} {res['json_tokens']:<10} {res['koda_tokens']:<10} {red:.2f}%")

if __name__ == "__main__":
    run_benchmark()
