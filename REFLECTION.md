# Reflection Questions

## 1. Why is an editable query window useful?

An editable query window is useful because it lets a user start with a working SQL example and then adjust it for the question they are trying to answer. Instead of being limited to fixed buttons or filters, the user can choose columns, add conditions, sort results, and limit the data in a more flexible way.

## 2. What kinds of mistakes can happen when users write SQL?

Users can make syntax mistakes such as missing commas, misspelling table or column names, forgetting quotation marks, or writing clauses in the wrong order. They can also write a query that runs but does not answer the right question, such as filtering on the wrong column or using a limit that hides important rows.

## 3. How does pandas help explore a dataset?

Pandas helps because it turns data into a DataFrame that is easy to preview, summarize, filter, and group. It can quickly show column names, row counts, missing patterns, summary statistics, and value counts, which makes it easier to understand the shape and quality of the dataset before doing deeper analysis.

## 4. Why should SQL filtering usually happen before pandas analysis?

SQL filtering should usually happen first because it can reduce the amount of data that needs to be loaded into pandas. This is especially important for larger datasets because the database can select only the needed rows and columns, while pandas can then focus on exploring a smaller and more useful result.

## 5. How did the repository design change in Milestone 2?

In Milestone 2, the repository layer became responsible for more than basic loading. It now provides methods for building a default SQL query, running an edited query, loading CSV data, listing SQLite tables, and creating DataFrame summaries. This keeps the Streamlit pages focused on the interface while the repository handles data access and reusable data logic.
