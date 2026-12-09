# SQL Problems

## Syntax errors
Check commas between columns, closed quotes and parentheses, and the order of clauses: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

## Column must appear in GROUP BY
Every selected column must either be in the GROUP BY clause or be inside an aggregate such as COUNT, SUM or MAX.

## WHERE versus HAVING
WHERE filters rows before grouping. HAVING filters groups after aggregation, so use it with aggregates such as `HAVING COUNT(*) > 5`.

## NULL problems
`column = NULL` never matches. Use `IS NULL` or `IS NOT NULL`. Any arithmetic with NULL gives NULL, so use `COALESCE(column, 0)` for a default.

## Duplicate rows after a JOIN
A join on a non-unique column multiplies rows. Check the join keys, or use `DISTINCT` or a subquery to remove duplicates.

## JOIN types
- **INNER JOIN:** only rows that match on both sides.
- **LEFT JOIN:** all rows from the left table, with NULLs where there is no match.
- Missing rows after a LEFT JOIN are often caused by a WHERE condition on the right table. Move it into the ON clause.

## Ambiguous column name
Two tables share a column name. Prefix it with the table or alias, for example `u.id`.

## Slow queries
- Add an index on columns used in WHERE and JOIN.
- Avoid `SELECT *` on large tables.
- Check the plan with `EXPLAIN`.
- Wrapping an indexed column in a function can stop the index from being used.

## Foreign key and unique constraint errors
Inserting a duplicate key, or a value that does not exist in the parent table, is rejected. Insert parent rows first and check for existing keys.
