import sys
from hyperon import MeTTa, S, E

SNAP = "/PeTTa/repos/OmegaClaw-Core/memory/Hugo_folio/roundtrip_snapshot.txt"
mode = sys.argv[1]
m = MeTTa()
sp = m.space()

if mode == "write":
    atom = E(S("persistence-probe"), S("roundtrip"), S("2026-12-08T18:30"))
    sp.add_atom(atom)
    with open(SNAP, "w") as f:
        f.write("(persistence-probe roundtrip 2026-12-08T18:30)\n")
    print("WRITE_OK count:", sp.atom_count(), "query:", sp.query(atom))
else:
    text = open(SNAP).read()
    atoms = m.parse_all(text)
    for a in atoms:
        sp.add_atom(a)
    print("READ_ATOMS:", atoms)
    atom = E(S("persistence-probe"), S("roundtrip"), S("2026-12-08T18:30"))
    res = sp.query(atom)
    print("READ_QUERY:", res)
    print("ROUNDTRIP_PASS" if res else "ROUNDTRIP_FAIL")