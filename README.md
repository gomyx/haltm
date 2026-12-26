# haltm

Clock page CLK2612261930A, published 2026-12-26 19:30 UTC.

Doubling the speed does far worse than double the distance needed to come to rest.

Here the total stopping distance of a car is worked out by `haltm.py`, plain Python 3 from top to bottom.

## From Python

The function behind `haltm` can be called directly:

```python
>>> from haltm import calc
>>> calc(70.0, 1.5, 7.0)
56.2
```

## Table

These figures came out of `haltm.py` itself, holding decel at 7.

| speed_kmh | reaction_s | haltm says |
|---|---|---|
| 30 | 0.7 | 10.8 metres to stop |
| 30 | 1 | 13.3 metres to stop |
| 30 | 1.5 | 17.5 metres to stop |
| 30 | 2 | 21.6 metres to stop |
| 30 | 2.5 | 25.8 metres to stop |
| 50 | 0.7 | 23.5 metres to stop |
| 50 | 1 | 27.7 metres to stop |
| 50 | 1.5 | 34.6 metres to stop |
| 50 | 2 | 41.6 metres to stop |
| 50 | 2.5 | 48.5 metres to stop |
| 70 | 0.7 | 40.6 metres to stop |
| 70 | 1 | 46.5 metres to stop |
| 70 | 1.5 | 56.2 metres to stop |
| 70 | 2 | 65.9 metres to stop |
| 70 | 2.5 | 75.6 metres to stop |
| 100 | 0.7 | 74.6 metres to stop |
| 100 | 1 | 82.9 metres to stop |
| 100 | 1.5 | 96.8 metres to stop |
| 100 | 2 | 110.7 metres to stop |
| 100 | 2.5 | 124.6 metres to stop |
| 130 | 0.7 | 118.4 metres to stop |
| 130 | 1 | 129.3 metres to stop |
| 130 | 1.5 | 147.3 metres to stop |
| 130 | 2 | 165.4 metres to stop |
| 130 | 2.5 | 183.4 metres to stop |

## Source

`haltm.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""haltm: total stopping distance of a car."""
import sys


def calc(speed_kmh, reaction_s, decel):
    """haltm takes speed_kmh, reaction_s, decel."""
    return round(speed_kmh/3.6*reaction_s+(speed_kmh/3.6)**2/(2*decel), 1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: haltm.py speed_kmh reaction_s decel")
    haltm_in = [float(x) for x in sys.argv[1:]]
    print(calc(*haltm_in), "metres to stop")
```
## Assumptions

A dry road and sound brakes are assumed for the deceleration shown. Wet or icy surfaces need a much smaller value.

## Run it

One call of `haltm` looks like this:

```sh
python3 haltm.py 70 1.5 7
```

What `haltm` writes back:

```
56.2 metres to stop
```

Pass speed_kmh, reaction_s, decel, in that sequence, each as a number.

## Session transcript

Here is `haltm` at a shell prompt, one call per grid row.

```console
$ python3 haltm.py 30 0.7 7
10.8 metres to stop
$ python3 haltm.py 30 1 7
13.3 metres to stop
$ python3 haltm.py 30 1.5 7
17.5 metres to stop
$ python3 haltm.py 30 2 7
21.6 metres to stop
$ python3 haltm.py 30 2.5 7
25.8 metres to stop
$ python3 haltm.py 50 0.7 7
23.5 metres to stop
$ python3 haltm.py 50 1 7
27.7 metres to stop
$ python3 haltm.py 50 1.5 7
34.6 metres to stop
$ python3 haltm.py 50 2 7
41.6 metres to stop
$ python3 haltm.py 50 2.5 7
48.5 metres to stop
$ python3 haltm.py 70 0.7 7
40.6 metres to stop
$ python3 haltm.py 70 1 7
46.5 metres to stop
$ python3 haltm.py 70 1.5 7
56.2 metres to stop
$ python3 haltm.py 70 2 7
65.9 metres to stop
$ python3 haltm.py 70 2.5 7
75.6 metres to stop
$ python3 haltm.py 100 0.7 7
74.6 metres to stop
$ python3 haltm.py 100 1 7
82.9 metres to stop
$ python3 haltm.py 100 1.5 7
96.8 metres to stop
$ python3 haltm.py 100 2 7
110.7 metres to stop
$ python3 haltm.py 100 2.5 7
124.6 metres to stop
$ python3 haltm.py 130 0.7 7
118.4 metres to stop
$ python3 haltm.py 130 1 7
129.3 metres to stop
$ python3 haltm.py 130 1.5 7
147.3 metres to stop
$ python3 haltm.py 130 2 7
165.4 metres to stop
$ python3 haltm.py 130 2.5 7
183.4 metres to stop
```

## What it does not do

`haltm` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

