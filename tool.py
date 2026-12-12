# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run
def main():
    p=argparse.ArgumentParser();p.add_argument("input");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input too large")
        result=run(json.loads(b.decode("utf-8")));print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):p.error("invalid input or unavailable local data")
if __name__=="__main__":main()
