# Contributing to the SQL examples

Use GitHub Issues to report a SQL or documentation issue. Include the query, expected and actual output, database engine and version, and a minimal synthetic example. For a change, fork the repository, create a branch, and open a pull request against `main`.

- Explain which behavior or documentation the change affects. Keep query changes and examples easy to review.
- Use synthetic fixtures. Keep credentials, personal information, and employer or customer data out of submissions. Submit only material you have the right to share under the terms described in [LICENSE-SCOPE.md](LICENSE-SCOPE.md).
- For SQLite query changes, extend the existing regression suite when behavior changes and run the test command in the [English README](README.en.md#run-the-regression-tests).
- For PostgreSQL query changes, include the demo schema and checks you used in the pull request. Keep the published copy under `public/sql/` in sync.
- If a change affects instructions or metric definitions in both language versions, update both where applicable.
