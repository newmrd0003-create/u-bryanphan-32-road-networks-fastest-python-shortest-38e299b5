# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/newmrd0003-create/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/newmrd0003-create/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## About

`main.py` reads T weighted directed road networks from `/input/<id>.in`
(stdin for local testing) and writes, per map, the count of nodes
reachable from the nearest dispatch hub and the sum of their shortest
distances to `/output/<id>.out`.

Multi-source Dijkstra over all hubs at once. The whole input is parsed
in one C-level `map(int, data.split())` pass, adjacency is a list of
`(v, w)` tuple lists, and the heap (the C `_heapq` module, imported
directly to skip compiling `heapq.py`) holds single packed integers
`(dist << 13) | node` instead of tuples. Reachable count and distance
sum come from C-level `list.count`/`sum` over the final distance array.
