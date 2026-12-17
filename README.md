# road-networks-20261217

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Liamabukcubung22/road-networks-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Liamabukcubung22/road-networks-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest-Python multi-source Dijkstra for up to 32 directed weighted road
networks: for each map, the count of nodes reachable from the nearest hub
and the sum of their shortest distances. Byte-token parsing with strided
`map(int, ...)` columns, roads packed into single ints in adjacency lists,
heap entries packed as `(distance << 13) | node` on the C `_heapq`, and a
16-bucket Dial ring for maps whose weights are all at most 15.

## Run it

```sh
python3 -P -s main.py
```

The program reads the single file in `/input` (`<id>.in`) and writes its
answers to `/output/<id>.out`, one `reachable sum` line per map.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
