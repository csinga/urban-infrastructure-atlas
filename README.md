# Streets, rivers and public services

Central Africa · Urban planning

A bridge can matter more to local access than the distance between two points on a city map.

I organized roads, river channels, contours, boundaries and facilities into separate QGIS layers. Residential and commercial zones show how settlement relates to floodplains and crossings. The public code tests what happens to connections between neighborhoods and services when a crossing is removed.

[![Urban land cover and transport on both banks of a river](https://csinga.github.io/previews/planning-1.jpg)](https://csinga.github.io/media/planning-1.jpg)

[Portfolio study](https://csinga.github.io/projects/planning/) · [Plate 1](https://csinga.github.io/media/planning-1.jpg) · [Plate 2](https://csinga.github.io/media/planning-2.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Closing both crossings adds seven minutes at A. The residential spur at E loses its only connection.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python bridges.py
python bridges.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](bridges.py) · [Tests](test_bridges.py)

## How it works

Specify undirected edges as start node, end node, travel minutes and link group. A multi-source Dijkstra search starts at all service nodes simultaneously. Run once on the complete graph and again without the closed groups. The difference measures the detour to the nearest remaining service.

## Interpretation and limits

Use consistent travel modes. The graph assumes two-way links and constant time. A null after closure indicates an unreachable node. A separate status distinguishes areas isolated even before the scenario.

Author · Cedric Singa
