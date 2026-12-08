from hyperon import MeTTa, S, E, V
import sys
m = MeTTa()
sp = m.space()
pat = E(S("persistence-probe"), S("roundtrip"), V("x"))
mode = sys.argv[1]
if mode == "control":
    ctrl = sp.query(pat)
    print("CONTROL_EMPTY:", ctrl.is_empty(), repr(ctrl))
    print("CONTROL_PASS_NO_MATCH" if ctrl.is_empty() else "CONTROL_UNEXPECTED_MATCH")
else:
    for a in m.parse_all(open("/PeTTa/repos/OmegaClaw-Core/memory/Hugo_folio/roundtrip_snapshot.txt").read()):
        sp.add_atom(a)
    res = sp.query(pat)
    print("LOADED_EMPTY:", res.is_empty(), repr(res))
    xval = None
    for b in res:
        print("VAL_x:", b["x"])
        xval = b["x"]
    absent = E(S("persistence-probe"), S("missing"), V("y"))
    ab = sp.query(absent)
    print("ABSENT_EMPTY:", ab.is_empty(), repr(ab))
    print("MRUN_REPRO:", m.run("(+ 1 2)"))
    ok = (not res.is_empty()) and ab.is_empty() and str(xval) == "2026-12-08T18:30"
    print("ROUNDTRIP_PASS" if ok else "ROUNDTRIP_FAIL")
