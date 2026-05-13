from __future__ import annotations

import argparse
import json

from .governance import DemoPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the HALO public demo pipeline.")
    parser.add_argument(
        "goal",
        nargs="?",
        default="check a browser page and download a report",
        help="Goal to route through the safe demo pipeline.",
    )
    args = parser.parse_args()

    result = DemoPipeline().run(args.goal)
    print(json.dumps(result.to_dict(), indent=2))


if __name__ == "__main__":
    main()
