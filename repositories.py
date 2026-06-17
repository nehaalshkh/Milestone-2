from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
SQLITE_DATABASE = DATA_DIR / "student_workbench.db"
CSV_DATASET = DATA_DIR / "student_courses.csv"


class RepositoryError(Exception):
    """Readable error raised by repositories for display in the UI."""


class DataFrameSummaryMixin:
    def get_dataframe_summary(self, df: pd.DataFrame) -> dict[str, Any]:
        numeric_columns = df.select_dtypes(include="number").columns.tolist()
        describe = pd.DataFrame()

        if not df.empty:
            try:
                describe = df.describe(include="all").transpose()
            except ValueError:
                describe = pd.DataFrame()

        return {
            "row_count": int(df.shape[0]),
            "column_count": int(df.shape[1]),
            "columns": df.columns.tolist(),
            "numeric_columns": numeric_columns,
            "describe": describe,
        }


class SQLiteRepository(DataFrameSummaryMixin):
    def __init__(self, database_path: Path = SQLITE_DATABASE) -> None:
        self.database_path = database_path

    def _connect(self) -> sqlite3.Connection:
        if not self.database_path.exists():
            raise RepositoryError(f"Database file was not found: {self.database_path.name}")
        return sqlite3.connect(self.database_path)

    def list_tables(self) -> list[str]:
        query = """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name NOT LIKE 'sqlite_%'
            ORDER BY name;
        """
        with self._connect() as connection:
            rows = connection.execute(query).fetchall()
        return [row[0] for row in rows]

    def get_default_select_query(self, table_name: str) -> str:
        safe_table = self._quote_identifier(table_name)
        return f"SELECT *\nFROM {safe_table}\nLIMIT 100;"

    def run_query(self, query: str) -> pd.DataFrame:
        cleaned_query = query.strip()
        if not cleaned_query:
            raise RepositoryError("Enter a SQL query before running it.")

        first_word = cleaned_query.split(None, 1)[0].lower()
        if first_word not in {"select", "with"}:
            raise RepositoryError("Only read-only SELECT queries are allowed in this app.")

        try:
            with self._connect() as connection:
                return pd.read_sql_query(cleaned_query, connection)
        except (sqlite3.Error, pd.errors.DatabaseError) as exc:
            raise RepositoryError(f"SQL error: {exc}") from exc

    def get_table_dataframe(self, table_name: str, limit: int = 500) -> pd.DataFrame:
        safe_table = self._quote_identifier(table_name)
        return self.run_query(f"SELECT * FROM {safe_table} LIMIT {int(limit)};")

    def _quote_identifier(self, identifier: str) -> str:
        if identifier not in self.list_tables():
            raise RepositoryError(f"Unknown table: {identifier}")
        return '"' + identifier.replace('"', '""') + '"'


class CSVRepository(DataFrameSummaryMixin):
    def __init__(self, csv_path: Path = CSV_DATASET) -> None:
        self.csv_path = csv_path

    def load_csv(self) -> pd.DataFrame:
        if not self.csv_path.exists():
            raise RepositoryError(f"CSV file was not found: {self.csv_path.name}")
        try:
            return pd.read_csv(self.csv_path)
        except pd.errors.ParserError as exc:
            raise RepositoryError(f"CSV parsing error: {exc}") from exc


def get_available_sources() -> dict[str, str]:
    return {
        "SQLite database": "sqlite",
        "CSV file": "csv",
    }
