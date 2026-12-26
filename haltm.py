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
