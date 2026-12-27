# Schema Introspection with PRAGMA

Advanced | db

Tools such as ORMs, migration scripts and admin screens need to ask the database about its own structure: which columns does a table have, what types are they, which one is the primary key? SQLite answers through `PRAGMA` commands, and many of them can also be used like tables inside a query.

Write a query that lists the structure of the `orders` table by reading `pragma_table_info('orders')`: return `name`, `type`, `"notnull"` and `pk` for every column.

### Constraints

- Columns, in order: `name`, `type`, `notnull`, `pk`
- Read from `pragma_table_info('orders')`
- One row per column of `orders`

### Hints

<details>
<summary>Hint 1</summary>

`SELECT ... FROM pragma_table_info('orders')` works like a table.

</details>

<details>
<summary>Hint 2</summary>

`notnull` is also a keyword, so quote it: `"notnull"`.

</details>
