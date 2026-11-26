#!/usr/bin/env python3
"""
ip_range_sampler_pandas.py
--------------------------
Same job as ip_range_sampler.py, but the sampled IPs land in a pandas
DataFrame first — useful when you want to filter, tag or join the result
before writing it out.

Key point: numpy.arange() applies the step, so only the SAMPLED addresses
are ever built. A /16 with step 5 creates 13,108 rows, not 65,536.

Usage:
    python3 ip_range_sampler_pandas.py 10.0.0.0/16
    python3 ip_range_sampler_pandas.py 10.0.0.0/16 --step 5 --hosts-only
"""

import argparse
import ipaddress
import sys

import numpy as np
import pandas as pd


def int_to_ipv4(values: np.ndarray) -> pd.Series:
    """
    Vectorised int -> dotted-quad conversion using bit shifts.

    Roughly 50x faster than .apply(ipaddress.IPv4Address) because it never
    creates a Python object per address.
    """
    o1 = (values >> 24) & 0xFF
    o2 = (values >> 16) & 0xFF
    o3 = (values >> 8) & 0xFF
    o4 = values & 0xFF

    return (
        pd.Series(o1).astype(str) + "." +
        pd.Series(o2).astype(str) + "." +
        pd.Series(o3).astype(str) + "." +
        pd.Series(o4).astype(str)
    )


def build_dataframe(cidr: str, step: int, offset: int, hosts_only: bool) -> pd.DataFrame:
    """Return a DataFrame holding every `step`-th address of the block."""
    network = ipaddress.ip_network(cidr, strict=False)

    if network.version != 4:
        raise ValueError("This pandas build handles IPv4 only (see note below)")

    first = int(network.network_address)
    last = int(network.broadcast_address)

    if hosts_only and network.prefixlen < 31:
        first += 1   # skip network address
        last -= 1    # skip broadcast address

    if first > last:
        raise ValueError("The range contains no usable addresses")

    # Step is applied here, so nothing unnecessary is ever materialised
    sampled = np.arange(first + offset, last + 1, step, dtype=np.int64)

    frame = pd.DataFrame({
        "ip_int": sampled,
        "ip_address": int_to_ipv4(sampled),
    })
    frame.insert(0, "index", np.arange(1, len(frame) + 1))
    frame["cidr"] = cidr

    return frame


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sample every Nth IP of a CIDR block into a pandas DataFrame + CSV."
    )
    parser.add_argument("cidr", help="Network in CIDR notation, e.g. 10.0.0.0/16")
    parser.add_argument("-s", "--step", type=int, default=5, help="Pick every Nth IP (default: 5)")
    parser.add_argument("-o", "--output", default=None, help="Output CSV path")
    parser.add_argument("--offset", type=int, default=0, help="Addresses to skip first")
    parser.add_argument("--hosts-only", action="store_true",
                        help="Exclude network and broadcast addresses")
    parser.add_argument("--keep-int", action="store_true",
                        help="Keep the ip_int column in the CSV (handy for sorting/joins)")

    args = parser.parse_args()

    if args.step < 1:
        parser.error("--step must be 1 or greater")

    try:
        frame = build_dataframe(args.cidr, args.step, args.offset, args.hosts_only)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not args.keep_int:
        frame = frame.drop(columns=["ip_int"])

    output = args.output or f"{args.cidr.replace('/', '_')}_every{args.step}.csv"
    frame.to_csv(output, index=False)

    print(frame.head())
    print(f"\nRows written : {len(frame):,} -> {output}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
