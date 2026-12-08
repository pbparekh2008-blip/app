"""
records.py - FILE 4 of 4: external data (CSV) + stored records.
CONNECTOR: uses get_connection() from db.py (table comes from schema.py).
Imported by: app.py
"""

import pandas as pd

from db import get_connection  # <-- connector to db.py


class RecordService:
    REQUIRED_COLUMNS = ["category", "label", "value"]  # adapt to your data

    def load_csv(self, path_or_buffer) -> pd.DataFrame:
        df = pd.read_csv(path_or_buffer)
        df.columns = [c.strip().lower() for c in df.columns]
        missing = [c for c in self.REQUIRED_COLUMNS if c not in df.columns]
        if missing:
            raise ValueError(f"CSV is missing required columns: {missing}")
        df["value"] = pd.to_numeric(df["value"], errors="coerce")
        return df.dropna(subset=["value"])

    def import_csv(self, path_or_buffer) -> int:
        df = self.load_csv(path_or_buffer)
        with get_connection() as conn:
            conn.execute("DELETE FROM records")
            df[self.REQUIRED_COLUMNS].to_sql(
                "records", conn, if_exists="append", index=False
            )
        return len(df)

    def get_all(self) -> pd.DataFrame:
        with get_connection() as conn:
            return pd.read_sql_query("SELECT * FROM records", conn)

    def summary_by_category(self) -> pd.DataFrame:
        df = self.get_all()
        if df.empty:
            return df
        return df.groupby("category")["value"].agg(["count", "mean", "sum"]).reset_index()