## Test Cases (Run 1)
| ID | Req | Input | Expected | Actual | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T1 | R7 | Start app without `expenses.json` | Creates `expenses.json` & shows menu | Creates `expenses.json` & shows menu | Pass |
| T2 | R2 | Menu `2` (empty data) | Shows `"No expenses recorded yet."` | Shows `"No expenses recorded yet."` | Pass |
| T3 | R4 | Menu `4` -> `-50000`, `abc` | Rejects invalid input & re-prompts | Rejects invalid input & re-prompts | Pass |
| T4 | R4 | Menu `4` -> `100000` | Sets budget to `Rp100,000` | Sets budget to `Rp100,000` | Pass |
| T5 | R1 | Menu `1` -> `0`, `25000`, `Makan`, `Nasi goreng` | Rejects `0`, adds `#1` without warning | Rejects `0`, adds `#1` without warning | Pass |
| T6 | R1, R4 | Menu `1` -> `60000`, `Nongkrong`, `Kopi` | Adds `#2` & shows 85.0% budget warning | Adds `#2` & shows 85.0% budget warning | Pass |
| T7 | R2 | Menu `2` (list expenses) | Displays table with `#1` & `#2` (Total `Rp85,000`) | Displays table with `#1` & `#2` (Total `Rp85,000`) | Pass |
| T8 | R6 | Menu `6` (category summary) | Shows `Nongkrong` (70.6%) & `Makan` (29.4%) | Shows `Nongkrong` (70.6%) & `Makan` (29.4%) | Pass |
| T9 | R5 | Menu `5` -> `150000`, people `0` then `4` | Rejects `0`, outputs `Rp37,500.00` per person | Rejects `0`, outputs `Rp37,500.00` per person | Pass |
| T10 | R3 | Menu `3` -> ID `99` | Shows `"Error: Expense with ID #99 not found."` | Shows `"Error: Expense with ID #99 not found."` | Pass |
| T11 | R3 | Menu `3` -> ID `1` | Deletes `#1` and updates `expenses.json` | Deletes `#1` and updates `expenses.json` | Pass |
| T12 | R7 | Exit (`0`), restart app, Menu `2` | Loads `#2` & `Rp100,000` budget from file | Loads `#2` & `Rp100,000` budget from file | Pass |
| T13 | R7 | Start app with corrupted `expenses.json` | Shows warning & starts with empty data | Shows warning & starts with empty data | Pass |
| T14 | — | Main menu -> `9` or `halo` | Shows invalid choice message without crash | Shows invalid choice message without crash | Pass |

## Summary
14 test cases. Run 1: 14 pass, 0 fail.
