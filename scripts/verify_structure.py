#!/usr/bin/env python3
"""Exact identities supporting the icosahedral presentation (no truncation).

Run from the repository root: python3 scripts/verify_structure.py
The Hochschild rank certificate has its own independent entry point.
"""
from pathlib import Path
import json
import re
import sympy as sp


def main():
    q, v, u, j = sp.symbols("q v u j")
    highest = (1 + q**3 * v**15) / ((1-q)*(1-q*v**6)*(1-q**2*v**10))
    hilbert = (1+10*q+10*q**2+q**3)/(1-q)**4
    assert sp.cancel((highest+2*v*sp.diff(highest,v)).subs(v,1)-hilbert) == 0
    f = -u**6 * (1+j)**3 / j**2
    g = -u**10 * (1+j)**5 / j**3
    h = u**15 * (1+j)**8 / j**5
    identities = [h**2+g**3+f**5, g**3/f**5-j, f*g/h-u]
    assert all(sp.cancel(x) == 0 for x in identities)
    # Weighted presentation h^2+g^3+z*f^5: all terms have bidegree (6,30).
    degrees = {"z": (1,0), "f": (1,6), "g": (2,10), "h": (3,15)}
    assert tuple(2*x for x in degrees["h"]) == (6,30)
    assert tuple(3*x for x in degrees["g"]) == (6,30)
    assert tuple(a+5*b for a,b in zip(degrees["z"],degrees["f"])) == (6,30)
    # Serre action on K_0 in the ordered exceptional basis (left modules).
    gram = sp.Matrix([[1,4,8,8], [0,1,3,7], [0,0,1,7], [0,0,0,1]])
    serre_inverse = -gram.T.inv()*gram  # S^{-1}[3]
    nilpotent = serre_inverse-sp.eye(4)
    assert [int((nilpotent**j).rank()) for j in range(1,5)] == [3,2,1,0]
    ranks = sp.Matrix([2,3,4,1])
    assert gram*nilpotent**3 == 22*ranks*ranks.T
    primitive = sp.Matrix([-2,5,-3,1])
    symmetric = gram+gram.T
    assert symmetric*primitive == sp.zeros(4,1)
    assert symmetric.adjugate() == 22*primitive*primitive.T
    structure_object = sp.Matrix([0,0,0,1])
    # (I-qT)^{-1} sums all powers, so this checks the whole Hilbert series.
    intrinsic_hilbert = (structure_object.T*gram*(sp.eye(4)-q*serre_inverse).inv()*structure_object)[0]
    assert sp.cancel(intrinsic_hilbert-hilbert) == 0
    root = Path(__file__).resolve().parents[1]
    main_tex = root / "papers/nc-mukai-umemura.tex"
    files = [main_tex] + sorted((root / "papers/sections").glob("*.tex"))
    text = "\n".join(p.read_text() for p in files)
    bib = (root / "papers/references.bib").read_text()
    keys = set(re.findall(r"@\w+\s*\{([^,]+),", bib))
    cites = set()
    for block in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text):
        cites.update(k.strip() for k in block.split(","))
    assert not cites-keys, f"Missing bibliography keys: {sorted(cites-keys)}"
    labels = re.findall(r"\\label\{([^}]+)\}", text)
    assert len(labels) == len(set(labels)), "Duplicate TeX labels"
    references = set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", text))
    assert not references-set(labels), f"Missing TeX labels: {sorted(references-set(labels))}"
    for relative in re.findall(r"\\input\{([^}]+)\}", main_tex.read_text()):
        assert (main_tex.parent / (relative+".tex")).is_file()
    print(json.dumps({
        "highest_weight_Hilbert_identity": "exact",
        "Klein_inverse_rational_identities": 3,
        "highest_weight_relation_bidegree": [6,30],
        "Serre_nilpotent_ranks": [3,2,1,0],
        "Euler_degree": 22,
        "intrinsic_anticanonical_Hilbert_identity": "exact",
        "bibliography_entries": len(keys),
        "cited_entries": len(cites),
        "TeX_labels": len(labels),
        "dangling_citations_or_labels": 0,
        "sympy_version": sp.__version__,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
