import pandas as pd

def reconstruct_abstract(inv_index):
    """Reconstruct the abstract from the inverted index."""
    if not inv_index:
        return None

    # Determine abstract length
    max_position = max(pos for positions in inv_index.values() for pos in positions)
    abstract_words = [None] * (max_position + 1)

    # Place words in correct positions
    for word, positions in inv_index.items():
        for pos in positions:
            abstract_words[pos] = word

    return " ".join(word for word in abstract_words if word is not None)


FIELDS = [
    "id",
    "doi",
    "title",
    "display_name",
    "relevance_score",
    "publication_year",
    "publication_date",
    "open_access",
    "abstract_inverted_index",
]


def construct_df(all_works, columns):
    """Construct a DataFrame from the list of works, keeping only specified fields."""
    corpus = []
    for work in all_works:
        element = []
        for field in columns:
            element.append(work.get(field, None))
        corpus.append(element)
    return pd.DataFrame(corpus, columns=columns)
