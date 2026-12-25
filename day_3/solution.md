Goal: Find all squares

For root node iterate over each neighbour and note the distance d

For each neighbour recursively go through each other neighbour at distance d

At recursion level 4. If the root node is at distance d we have a perfect square.
Return the set of coordinates creating the perfect square

- At each recursion level create a list of all the sets of coordinates creating a perfect square
- The list needs to be constantly checked for duplicates. Use if s not in list: add(s) to list

````

In [6]: a = frozenset([(1,2),(3,4)])

In [7]: print(a)
frozenset({(1, 2), (3, 4)})

In [8]: b = frozenset([(1,2),(3,4)])

In [9]: c = frozenset([(11,22),(33,44)])

In [10]: print(a)
frozenset({(1, 2), (3, 4)})

In [12]: print(b)
frozenset({(1, 2), (3, 4)})

In [13]: print(c)
frozenset({(11, 22), (33, 44)})

In [14]: aa = frozenset(a | c)

In [15]: print(aa)
frozenset({(1, 2), (3, 4), (11, 22), (33, 44)})

In [16]: aaa = frozenset(aa | c)

In [17]: print(aaa)
frozenset({(1, 2), (3, 4), (11, 22), (33, 44)})
````
