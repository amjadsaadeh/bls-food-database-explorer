"""3D t-SNE visualization of food embeddings stored in ChromaDB.

Each data point represents a food item. Colors are assigned by the first
letter of the bls_code. Opens an interactive plot in the browser.

Run from the backend/ directory:
    python scripts/visualize_chroma_tsne.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import numpy as np
import plotly.graph_objects as go
from sklearn.manifold import TSNE
import chromadb

CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "foods"


def visualize() -> None:
    print("Loading embeddings from ChromaDB...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_collection(name=COLLECTION_NAME)

    result = collection.get(include=["embeddings", "documents", "metadatas"])

    embeddings = np.array(result["embeddings"])
    names = result["documents"]
    bls_codes = [m["bls_code"] for m in result["metadatas"]]

    print(f"Loaded {len(names)} items. Running t-SNE...")

    tsne = TSNE(n_components=3, random_state=42, verbose=1)
    coords = tsne.fit_transform(embeddings)

    # Assign a color per unique first letter of bls_code
    first_letters = [code[0].upper() if code else "?" for code in bls_codes]
    unique_letters = sorted(set(first_letters))
    color_map = {
        letter: f"hsl({int(i * 360 / len(unique_letters))}, 70%, 55%)"
        for i, letter in enumerate(unique_letters)
    }

    traces = []
    for letter in unique_letters:
        mask = [i for i, l in enumerate(first_letters) if l == letter]
        traces.append(
            go.Scatter3d(
                x=coords[mask, 0],
                y=coords[mask, 1],
                z=coords[mask, 2],
                mode="markers",
                name=f"BLS: {letter}",
                marker=dict(size=3, color=color_map[letter], opacity=0.8),
                text=[
                    f"{names[i]}<br>BLS: {bls_codes[i]}" for i in mask
                ],
                hoverinfo="text",
            )
        )

    fig = go.Figure(
        data=traces,
        layout=go.Layout(
            title="Food embeddings — 3D t-SNE (colored by first BLS-code letter)",
            scene=dict(
                xaxis_title="t-SNE 1",
                yaxis_title="t-SNE 2",
                zaxis_title="t-SNE 3",
            ),
            legend_title="First BLS letter",
        ),
    )

    fig.show()


if __name__ == "__main__":
    visualize()
