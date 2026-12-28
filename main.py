"""Map voxel coordinates into world space and back."""

import json
import sys
from pathlib import Path


def run(affine, point, inverse):
    if len(point)!=3 or len(affine)!=4 or any(len(r)!=4 for r in affine) or affine[3]!=[0,0,0,1]:
        raise ValueError("Expected a 3D point and affine transform")
    if not inverse:
        return [sum(a*b for a,b in zip(row, point+[1])) for row in affine[:3]]
    rows = [r[:3]+[v-r[3]] for r,v in zip(affine,point)]
    for i in range(3):
        p = max(range(i,3), key=lambda j: abs(rows[j][i]))
        rows[i],rows[p] = rows[p],rows[i]
        pivot = rows[i][i]
        if abs(pivot)<1e-12:
            raise ValueError("Singular or ill-conditioned affine")
        rows[i] = [v/pivot for v in rows[i]]
        for j in range(3):
            if i != j:
                rows[j] = [v-rows[j][i]*w for v,w in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
