"""Streets, rivers and public services."""

from collections import defaultdict
from heapq import heapify, heappush, heappop
from math import isfinite, inf


def nearest(data, closed):
    graph = defaultdict(list)
    for a,b,t,key in data["edges"]:
        if not isfinite(t) or t<=0:
            raise ValueError("Invalid travel time")
        if key not in closed:
            graph[a].append((b,t))
            graph[b].append((a,t))
    best = {k:0 for k in data["services"]}
    queue = [(0,k) for k in best]
    heapify(queue)
    while queue:
        cost,u = heappop(queue)
        if cost != best[u]:
            continue
        for v,t in graph[u]:
            if cost+t < best.get(v,inf):
                best[v] = cost+t
                heappush(queue,(cost+t,v))
    return best


def analyze(data):
    before, after = nearest(data,set()), nearest(data,set(data["closed"]))
    out = {}
    for node,kind in data["areas"].items():
        a,b = before.get(node), after.get(node)
        state = "unserved" if a is None else "isolated" if b is None else "connected"
        out[node] = dict(land_use=kind, status=state, baseline_min=a, scenario_min=b,
                         detour_min=b-a if state=="connected" else None)
    return out

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
