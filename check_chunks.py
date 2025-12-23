import requests
import json

# -----------------------------
# Create embedding (batch call)
# -----------------------------
def create_embedding(text_list):
    r = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text_list
        }
    )

    data = r.json()
    if "embeddings" not in data:
        raise RuntimeError(data)

    return data["embeddings"]


# -----------------------------
# CONFIG
# -----------------------------
JSON_FILE = "07_Id_Classes_in_HTML_Sigma_Web_Development_Course_.mp3.json"
BATCH_SIZE = 32

with open(f"jsons/{JSON_FILE}", encoding="utf-8") as f:
    content = json.load(f)

print(f"\n📄 Checking file: {JSON_FILE}")
print(f"Total chunks: {len(content['chunks'])}\n")

bad_chunks = []  # store full chunk info

texts = []
indices = []

# -----------------------------
# Batch scan
# -----------------------------
for idx, c in enumerate(content["chunks"]):
    text = c.get("text", "").strip()
    if not text:
        continue

    texts.append(text)
    indices.append(idx)

    if len(texts) == BATCH_SIZE:
        try:
            create_embedding(texts)
        except:
            # pinpoint which chunk failed
            for i, t in zip(indices, texts):
                try:
                    create_embedding([t])
                except:
                    bad_chunks.append((i, content["chunks"][i]))

        texts, indices = [], []

# -----------------------------
# Leftover batch
# -----------------------------
if texts:
    try:
        create_embedding(texts)
    except:
        for i, t in zip(indices, texts):
            try:
                create_embedding([t])
            except:
                bad_chunks.append((i, content["chunks"][i]))

# -----------------------------
# RESULT
# -----------------------------
if bad_chunks:
    print("❌ SKIPPED CHUNKS:\n")
    for idx, ch in bad_chunks:
        print(f"🔹 Chunk index: {idx}")
        print(f"   start : {ch.get('start')}")
        print(f"   end   : {ch.get('end')}")
        print(f"   text  : {ch.get('text')}")
        print("-" * 60)
else:
    print("✅ No bad chunks found")
