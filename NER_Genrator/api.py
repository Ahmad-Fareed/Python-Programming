import json
import os
import urllib.error
import urllib.request


HF_NER_URL = "https://api-inference.huggingface.co/models/dslim/bert-base-NER"


def perform_ner(text):
    text = text.strip()
    if not text:
        return {"ok": False, "error": "Please enter some text."}

    token = os.getenv("HF_API_TOKEN", "").strip()
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    payload = json.dumps({"inputs": text}).encode("utf-8")
    request = urllib.request.Request(HF_NER_URL, data=payload, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw_result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="ignore") if exc.fp else ""
        message = error_body or str(exc)
        return {"ok": False, "error": f"NER API request failed: {message}"}
    except Exception as exc:
        return {"ok": False, "error": f"NER API request failed: {exc}"}

    if isinstance(raw_result, dict) and raw_result.get("error"):
        return {"ok": False, "error": raw_result["error"]}

    entities = []
    for item in raw_result if isinstance(raw_result, list) else []:
        entities.append(
            {
                "word": item.get("word", ""),
                "label": item.get("entity_group") or item.get("entity", ""),
                "score": round(float(item.get("score", 0.0)) * 100, 2),
                "start": item.get("start"),
                "end": item.get("end"),
            }
        )

    return {"ok": True, "entities": entities}