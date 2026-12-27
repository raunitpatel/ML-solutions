# Table Statistics with ANALYZE

Advanced | db

The query planner chooses between plans by estimating how many rows each step touches. Those estimates come from **statistics** about your data. SQLite keeps them in a table called `sqlite_stat1`, which is created and filled by the `ANALYZE` command.

The `orders` table (5,000 rows) has two indexes: `idx_orders_customer` and `idx_orders_status`. Run `ANALYZE`, then return the columns `tbl`, `idx` and `stat` from `sqlite_stat1`, ordered by `tbl` and then `idx`.

### Constraints

- Run `ANALYZE;` first
- Return `tbl`, `idx`, `stat` from `sqlite_stat1`
- Order by `tbl`, then `idx`

### Hints

<details>
<summary>Hint 1</summary>

`ANALYZE;` has no arguments for the whole database.

</details>

<details>
<summary>Hint 2</summary>

`sqlite_stat1` appears only after `ANALYZE` has run.

</details>
