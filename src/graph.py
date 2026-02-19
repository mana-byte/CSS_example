import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from reconstruct_data import construct_df, FIELDS, reconstruct_abstract

all_works = pd.read_pickle("data/results.pkl")

df = construct_df(all_works, FIELDS)

# Reconstruct abstracts and drop the inverted index column
df["abstract"] = df["abstract_inverted_index"].apply(reconstruct_abstract)
df.drop(columns=["abstract_inverted_index"], inplace=True)

df = df.loc[df["publication_year"] >= 1990]

sns.barplot(data=df, x="publication_year", y="relevance_score", estimator="mean", errorbar=None)
plt.title("Average Relevance Score by Publication Year for Stanford")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig('plots/plot.png', dpi=250)
