"""Run: python -m unittest discover -s tests -p test_operations_cases.py"""
import sqlite3
import unittest
from pathlib import Path

SQL = (Path(__file__).resolve().parents[1] / "sql/operations_cases.sql").read_text(encoding="utf-8")
QUERIES = [q.strip() for q in SQL.split(";") if q.strip() and not all(l.startswith("--") for l in q.strip().splitlines())]
# Comments contain semicolons; strip comments before splitting.
QUERIES = [q.strip() for q in "\n".join(l for l in SQL.splitlines() if not l.startswith("--")).split(";") if q.strip()]

class OperationsCases(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
    def tearDown(self):
        self.db.close()
    def test_first_negative(self):
        self.db.executescript("""CREATE TABLE movements(id INTEGER PRIMARY KEY,sku TEXT,warehouse TEXT,event_time TEXT,document_id TEXT,delta INTEGER);
        INSERT INTO movements VALUES(1,'A','W','2026-01-01','opening',5),(2,'A','W','2026-01-02','issue',-6),(3,'A','W','2026-01-02','later',-2),(4,'A','X','2026-01-02','receipt',8);""")
        self.assertEqual(self.db.execute(QUERIES[0]).fetchall(), [('A','W',2,'issue','2026-01-02',-1)])
    def test_no_join_multiplication(self):
        self.db.executescript("""CREATE TABLE orders(id INTEGER PRIMARY KEY,amount INTEGER);
        CREATE TABLE receipts(order_id INTEGER,amount INTEGER);
        CREATE TABLE payments(order_id INTEGER,amount INTEGER);
        INSERT INTO orders VALUES(1,100),(2,50);
        INSERT INTO receipts VALUES(1,20),(1,30);
        INSERT INTO payments VALUES(1,10),(1,15);""")
        self.assertEqual(sorted(self.db.execute(QUERIES[1]).fetchall()), [(1,100,50,25,50,75),(2,50,0,0,50,50)])
    def test_plan_actual_keys(self):
        self.db.executescript("""CREATE TABLE plans(period TEXT,department TEXT,amount INTEGER);
        CREATE TABLE actuals(period TEXT,department TEXT,amount INTEGER);
        INSERT INTO plans VALUES('Jan','A',60),('Jan','A',40),('Jan','B',50),('Jan','D',0);
        INSERT INTO actuals VALUES('Jan','A',80),('Jan','A',40),('Jan','C',20),('Jan','D',10);""")
        self.assertEqual(self.db.execute(QUERIES[2]).fetchall(), [('Jan','A',100,120,20,20.0),('Jan','B',50,None,-50,-100.0),('Jan','C',None,20,20,None),('Jan','D',0,10,10,None)])

if __name__ == "__main__":
    unittest.main()
