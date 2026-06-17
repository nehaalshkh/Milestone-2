from __future__ import annotations

import pandas as pd
import streamlit as st

from repositories import CSVRepository, RepositoryError, SQLiteRepository, get_available_sources


st.set_page_config(
    page_title="Milestone 2 Data Workbench",
    page_icon=":bar_chart:",
    layout="wide",
)


@st.cache_data(show_spinner=False)
def load_csv_data() -> pd.DataFrame:
    return CSVRepository().load_csv()


@st.cache_data(show_spinner=False)
def load_sqlite_table(table_name: str) -> pd.DataFrame:
    return SQLiteRepository().get_table_dataframe(table_name)


@st.cache_data(show_spinner=False)
def run_sql_query(query: str) -> pd.DataFrame:
    return SQLiteRepository().run_query(query)


def show_pandas_explorer(df: pd.DataFrame, summary: dict) -> None:
    st.subheader("Dataset Preview")
    st.dataframe(df.head(100), width="stretch")

    metric_left, metric_right = st.columns(2)
    metric_left.metric("Rows", f"{summary['row_count']:,}")
    metric_right.metric("Columns", f"{summary['column_count']:,}")

    st.subheader("Column Names")
    st.write(", ".join(summary["columns"]))

    if not summary["describe"].empty:
        st.subheader("Summary Statistics")
        st.dataframe(summary["describe"], width="stretch")
    else:
        st.info("Summary statistics are not available for this dataset.")

    st.subheader("Column Value Counts")
    selected_column = st.selectbox("Choose a column", summary["columns"])
    value_counts = df[selected_column].value_counts(dropna=False).reset_index()
    value_counts.columns = [selected_column, "count"]
    st.dataframe(value_counts, width="stretch")

    st.subheader("Chart")
    if selected_column in summary["numeric_columns"]:
        st.bar_chart(df[selected_column])
    else:
        chart_data = value_counts.head(15).set_index(selected_column)
        st.bar_chart(chart_data)


def show_editable_query_for_sqlite(repository: SQLiteRepository, table_name: str) -> None:
    st.subheader("Editable SQL Query")
    starter_query = repository.get_default_select_query(table_name)
    query = st.text_area("SQL query", value=starter_query, height=180)

    if st.button("Run SQL query", type="primary"):
        try:
            results = run_sql_query(query)
        except RepositoryError as exc:
            st.error(str(exc))
        else:
            st.success(f"Query returned {len(results):,} row(s).")
            st.dataframe(results, width="stretch")


def show_editable_query_for_csv(df: pd.DataFrame) -> None:
    st.subheader("CSV Preview")
    st.info(
        "CSV files do not support SQL directly in this version. "
        "You can still preview the CSV data and use the Pandas Explorer tab."
    )
    st.dataframe(df.head(100), width="stretch")


def main() -> None:
    st.title("Milestone 2 Data Workbench")
    st.caption("Editable SQL queries and pandas-based dataset exploration.")

    source_options = get_available_sources()
    source_label = st.sidebar.radio("Choose a data source", list(source_options.keys()))
    source_type = source_options[source_label]

    sqlite_repository = SQLiteRepository()
    csv_repository = CSVRepository()

    try:
        if source_type == "sqlite":
            tables = sqlite_repository.list_tables()
            if not tables:
                st.warning("No tables were found in the SQLite database.")
                return
            selected_table = st.sidebar.selectbox("Choose a SQLite table", tables)
            dataset = load_sqlite_table(selected_table)
            summary = sqlite_repository.get_dataframe_summary(dataset)
        else:
            selected_table = None
            dataset = load_csv_data()
            summary = csv_repository.get_dataframe_summary(dataset)
    except RepositoryError as exc:
        st.error(str(exc))
        return

    overview_tab, query_tab, pandas_tab = st.tabs(
        ["Dataset Overview", "Editable Query", "Pandas Explorer"]
    )

    with overview_tab:
        st.subheader("Selected Dataset")
        if source_type == "sqlite":
            st.write(f"SQLite table: `{selected_table}`")
        else:
            st.write("CSV file: `data/student_courses.csv`")
        st.dataframe(dataset.head(25), width="stretch")

    with query_tab:
        if source_type == "sqlite" and selected_table is not None:
            show_editable_query_for_sqlite(sqlite_repository, selected_table)
        else:
            show_editable_query_for_csv(dataset)

    with pandas_tab:
        show_pandas_explorer(dataset, summary)


if __name__ == "__main__":
    main()
