#!/usr/bin/env python3
"""Run note examples in memory. No database files or network calls are used."""
from pathlib import Path
import math
import re
import sqlite3

ROOT = Path(__file__).resolve().parents[1]

def sql_blocks(filename):
    return re.findall(r'```sql\n(.*?)\n```', (ROOT / filename).read_text(), re.S)

def new_db():
    return sqlite3.connect(':memory:', isolation_level=None)

def run_sqlite():
    with new_db() as db:
        db.executescript(sql_blocks('Unit 3 Advanced Transactions.md')[0])
        assert db.execute('SELECT qty FROM item WHERE id=1').fetchone() == (8,)
        # Inner release is not an outer commit.
        db.executescript('BEGIN; SAVEPOINT s; UPDATE item SET qty=99; RELEASE s; ROLLBACK;')
        assert db.execute('SELECT qty FROM item WHERE id=1').fetchone() == (8,)
    print('Savepoint: final quantity 8; outer rollback still works after inner release.')

    with new_db() as db:
        db.executescript(sql_blocks('Unit 4 Active and Real Time Databases.md')[0])
        db.execute('INSERT INTO sensor VALUES (1,35)')
        assert db.execute('SELECT count(*) FROM alert').fetchone() == (0,)
        for value in (42,43,38):
            db.execute('UPDATE sensor SET temp=? WHERE id=1', (value,))
        assert db.execute('SELECT kind FROM alert WHERE sensor_id=1 ORDER BY rowid').fetchall() == [('HIGH',),('NORMAL',)]
        db.execute('INSERT INTO sensor VALUES (2,45)')
        for value in (40,39,40):
            db.execute('UPDATE sensor SET temp=? WHERE id=2', (value,))
        assert db.execute('SELECT kind FROM alert WHERE sensor_id=2 ORDER BY rowid').fetchall() == [('HIGH',),('NORMAL',),('HIGH',)]
        # The trigger log is rolled back with the triggering transaction.
        before = db.execute('SELECT count(*) FROM alert').fetchone()[0]
        db.executescript('BEGIN; INSERT INTO sensor VALUES(3,50); ROLLBACK;')
        assert db.execute('SELECT count(*) FROM alert').fetchone()[0] == before
        assert db.execute('SELECT * FROM sensor WHERE id=3').fetchall() == []
    print('Triggers: HIGH then NORMAL; boundary 40, repeated high, insert-high, and rollback checked.')

    with new_db() as db:
        block = sql_blocks('Unit 4 Active and Real Time Databases.md')[1]
        db.executescript(block)
        query = block[block.index('WITH RECURSIVE'):]
        expected = [('A',),('B',),('C',),('D',)]
        assert db.execute(query).fetchall() == expected
        db.executescript("INSERT INTO edge VALUES ('D','A'),('A','B'),('X','Y');")
        assert db.execute(query).fetchall() == expected
    print('Recursive SQL: A, B, C, D; cycle, duplicate link, and disconnected nodes checked.')

def run_worked_examples():
    edges = {('a','b'),('b','c'),('c','d')}
    paths = set(edges)
    additions = [len(paths)]
    while True:
        extra = {(x,z) for x,y in paths for a,z in edges if y==a} - paths
        additions.append(len(extra))
        if not extra:
            break
        paths |= extra
    assert additions == [3,2,1,0]
    assert paths == edges | {('a','c'),('b','d'),('a','d')}
    print('Datalog: new path counts 3, 2, 1, 0; six final pairs.')

    table = [(1,'Asha','Bhopal',500),(2,'Ravi','Indore',600),(3,'Neha','Bhopal',700)]
    bhopal = [r for r in table if r[2]=='Bhopal']
    indore = [r for r in table if r[2]=='Indore']
    assert set(bhopal) | set(indore) == set(table)
    assert not set(bhopal) & set(indore)
    personal = {r[0]:r[:3] for r in table}
    fee = {r[0]:r[3] for r in table}
    assert [personal[k]+(fee[k],) for k in sorted(personal)] == table
    local = [sum(part) for part in [(10,20),(30,40),(50,60)]]
    assert local == [30,70,110] and sum(local)==210
    print('Fragments reconstruct the table. Parallel sum is 210.')

    class Node:
        def __init__(self, point, depth):
            self.point, self.axis = point, depth % 2
            self.left = self.right = None
    def insert(node, point, depth=0):
        if node is None:
            return Node(point,depth)
        side = 'left' if point[node.axis] < node.point[node.axis] else 'right'
        setattr(node,side,insert(getattr(node,side),point,depth+1))
        return node
    def range_search(node, low, high):
        if node is None:
            return set()
        point, axis = node.point, node.axis
        found = {point} if all(low[i] <= point[i] <= high[i] for i in range(2)) else set()
        if low[axis] < point[axis]:
            found |= range_search(node.left,low,high)
        if high[axis] >= point[axis]:
            found |= range_search(node.right,low,high)
        return found
    tree = None
    for point in [(5,4),(2,3),(8,7),(1,6),(3,2),(7,5),(9,8)]:
        tree = insert(tree,point)
    assert tree.left.left.point == (3,2) and tree.left.right.point == (1,6)
    assert tree.right.left.point == (7,5) and tree.right.right.point == (9,8)
    assert range_search(tree,(0,0),(4,4)) == {(2,3),(3,2)}
    print('k-d tree: branches match the diagram; range gives (2,3) and (3,2).')

    # Rectangles: xmin, xmax, ymin, ymax. Boundary intersection counts.
    objects = {'A':(1,3,1,3),'B':(4,5,1,2),'C':(7,9,6,8),'D':(8,10,2,4)}
    def intersects(a,b):
        return a[0] <= b[1] and b[0] <= a[1] and a[2] <= b[3] and b[2] <= a[3]
    query = (1,3.5,1,3.5)
    assert intersects((1,5,1,3),query)
    assert not intersects((7,10,2,8),query)
    assert [key for key,value in objects.items() if intersects(value,query)] == ['A']
    assert math.hypot(3,4)==5 and math.hypot(6,8)==10
    assert [6/10,3/10,1/10] == [0.6,0.3,0.1]
    print('R-tree query: A only. GIS distances: 5 km and 10 km. Histogram: 0.6, 0.3, 0.1.')

    # Check the arithmetic of the conceptual recovery examples.
    a,b = 1000,500
    a,b = a-100,b+100  # committed T1
    a += 50            # incomplete T2
    a -= 50            # undo T2
    assert (a,b) == (900,600)
    seats = 10-1-1+1
    assert seats == 9
    assert 10-2-3 == 5
    print('Recovery result: A=900, B=600. Seat inverse leaves 9. Stock after both sales is 5.')

if __name__ == '__main__':
    run_sqlite()
    run_worked_examples()
    print('All practice checks passed. Oracle and GemStone were not executed.')
