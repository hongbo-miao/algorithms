# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/691cfb44ba2fba0a9e173e8b/practice?questionId=691cfb5cba2fba0a9e173e8c

from typing import List
from functools import cmp_to_key


class Table:
    def __init__(self, column_names: List[str]):
        self.column_names = column_names
        self.rows = {}  # row_id -> {column: value}

    def insert(self, values: List[str]) -> None:
        row_id = len(self.rows)  # 0, 1, 2, ...
        row = {}
        for column, value in zip(self.column_names, values):
            row[column] = self._to_value(value)
        self.rows[row_id] = row

    def select(self, conditions: List[List[str]], order_by: List[str]) -> List[int]:
        # Step 1: keep the rows that match every condition
        matching_ids = []
        for row_id, row in self.rows.items():
            if all(self._matches(row, cond) for cond in conditions):
                matching_ids.append(row_id)

        # Step 2: sort by the order_by columns, using the first column,
        # then the next one to break ties
        def compare_rows(id1, id2):
            for col in order_by:
                result = self._compare(self.rows[id1][col], self.rows[id2][col])
                if result != 0:
                    return result
            return 0

        matching_ids.sort(key=cmp_to_key(compare_rows))
        return matching_ids

    def _to_value(self, text: str):
        """'30' -> 30 (int), 'Alice' -> 'Alice' (str)."""
        try:
            return int(text)
        except ValueError:
            return text

    def _compare(self, a, b) -> int:
        """Return -1 if a < b, 1 if a > b, 0 if equal.
        A number and a string can't be compared, so they count as equal."""
        if type(a) != type(b):
            return 0
        if a < b:
            return -1
        if a > b:
            return 1
        return 0

    def _matches(self, row: dict, condition: List[str]) -> bool:
        column, op, text = condition      # e.g. ["age", ">", "28"]
        result = self._compare(row[column], self._to_value(text))

        if op == "=":
            return result == 0
        if op == ">":
            return result > 0
        if op == "<":
            return result < 0
        return False


class SQLManager:
    def __init__(self):
        self.tables = {}  # table name -> Table

    def createTable(self, tableName: str, columnNames: List[str]) -> None:
        self.tables[tableName] = Table(columnNames)

    def insert(self, tableName: str, values: List[str]) -> None:
        self.tables[tableName].insert(values)

    def select(self, tableName: str, conditions: List[List[str]], orderBy: List[str]) -> List[int]:
        return self.tables[tableName].select(conditions, orderBy)