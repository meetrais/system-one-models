"""Check whether a parcel is crushed using a JPEG photo and Decision 1.1."""

import argparse
import base64
import json
from pathlib import Path

from decision_client import evaluate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "image", nargs="?", type=Path, default=Path("box.jpg"), help="Local JPEG photo."
    )
    args = parser.parse_args()
    img_b64 = base64.b64encode(args.image.read_bytes()).decode("ascii")
    body = {
        "assets": {
            "pkg": {"type": "image", "format": "jpeg", "data_base64": img_b64}
        },
        "state": {"photo": "image:pkg", "order_id": "A-102"},
        "questions": {
            "damaged": {"type": "noul", "instructions": "Is the parcel crushed?"}
        },
    }
    print(json.dumps(evaluate(body), indent=2))


if __name__ == "__main__":
    main()
