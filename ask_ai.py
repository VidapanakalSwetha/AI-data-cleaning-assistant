import pandas as pd
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

df = pd.read_csv("retail_store_sales.csv")

issues = {
    "missing_values": df.isnull().sum().to_dict(),
    "dtypes": df.dtypes.astype(str).to_dict(),
    "sample_bad_rows": df[df.isnull().any(axis=1)].head(3).to_dict()
}

prompt = f"""Given this data profile from a retail sales dataset:
{json.dumps(issues, indent=2, default=str)}

For each column with missing values, suggest a specific, concrete cleaning step.
Name the exact column and the exact fix (e.g., "fill with median", "recompute from other columns", "treat missing as False", etc.).
Be specific — no vague advice."""

model = genai.GenerativeModel("gemini-flash-latest")
response = model.generate_content(prompt)

print(response.text)