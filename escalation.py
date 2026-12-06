import argparse
import json
DEFAULT=((0,"operations analyst"),(4,"operations lead"),(24,"incident manager"))
def owner(hours: float, matrix=DEFAULT) -> str:
    if hours<0: raise ValueError("Delay must be non-negative")
    rules=sorted(matrix)
    if not rules or rules[0][0]!=0 or len({r[0] for r in rules})!=len(rules):
        raise ValueError("Matrix must begin at zero and have unique thresholds")
    return max((r for r in rules if r[0]<=hours),key=lambda r:r[0])[1]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("hours",type=float)
    p.add_argument("--matrix")
    a=p.parse_args()
    matrix=DEFAULT
    if a.matrix:
        with open(a.matrix) as f: matrix=json.load(f)
    print(owner(a.hours,matrix))
if __name__=="__main__": main()
