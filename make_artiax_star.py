#!/usr/bin/env python3

import sys
from pathlib import Path

KEEP = [
    "_rlnTomoName",
    "_rlnCoordinateX",
    "_rlnCoordinateY",
    "_rlnCoordinateZ",
    "_rlnOriginXAngst",
    "_rlnOriginYAngst",
    "_rlnOriginZAngst",
    "_rlnAngleRot",
    "_rlnAngleTilt",
    "_rlnAnglePsi",
]

if len(sys.argv) < 2:
    print("Usage: python3 make_artiax_star.py run_data.star [another.star ...]")
    sys.exit(1)

for starfile in sys.argv[1:]:
    infile = Path(starfile)
    outfile = infile.with_name("artiax_" + infile.name)

    headers = []
    rows = []
    in_loop = False

    with open(infile, "r") as f:
        for raw in f:
            line = raw.strip()

            if not line:
                continue

            if line.startswith("loop_"):
                in_loop = True
                continue

            if in_loop and line.startswith("_"):
                headers.append(line.split()[0])
                continue

            if in_loop and headers and not line.startswith("data_"):
                tokens = line.split()
                if len(tokens) >= len(headers):
                    rows.append({h: tokens[i] for i, h in enumerate(headers)})

    missing = [h for h in KEEP if h not in headers]
    if missing:
        print(f"ERROR: {infile} is missing required columns:")
        for h in missing:
            print(f"  {h}")
        continue

    with open(outfile, "w") as f:
        f.write("data_particles\n\n")
        f.write("loop_\n")

        for i, h in enumerate(KEEP, start=1):
            f.write(f"{h} #{i}\n")

        for row in rows:
            f.write(" ".join(row[h] for h in KEEP) + "\n")

    print(f"Wrote {outfile}")
