import pcbnew

if not hasattr(pcbnew.SwigPyIterator, "next"):
    pcbnew.SwigPyIterator.next = pcbnew.SwigPyIterator.__next__

SRC = "/home/mihneag/another_amp/amp/amp.kicad_pcb"
DST = "/home/mihneag/another_amp/amp/amp_copy.kicad_pcb"
DX, DY = pcbnew.FromMM(75), pcbnew.FromMM(0)

b = pcbnew.LoadBoard(SRC)
pairs = {
 "Q1":"Q2","Q3":"Q4","Q5":"Q6","Q7":"Q8","Q9":"Q10","Q11":"Q12","Q13":"Q14","Q15":"Q17","Q16":"Q18",
 "R1":"R2","R3":"R4","R5":"R6","R7":"R8","R9":"R10","R11":"R12","R13":"R14","R15":"R16",
 "R17":"R20","R18":"R21","R19":"R22","R23":"R24","R25":"R26","R27":"R29","R28":"R30","R31":"R32",
 "C1":"C2","C3":"C4","C5":"C6","C7":"C8","C9":"C10","C11":"C12","C13":"C14","C15":"C17",
 "C16":"C18","C19":"C20","C21":"C22","D1":"D2","F3":"F4","F1":"F2","RV2":"RV3"}

netmap, xs, ys = {}, [], []
for L, R in pairs.items():
    fl, fr = b.FindFootprintByReference(L), b.FindFootprintByReference(R)
    bb = fl.GetBoundingBox()
    xs += [bb.GetLeft(), bb.GetRight()]; ys += [bb.GetTop(), bb.GetBottom()]
    for pl in fl.Pads():
        pr = fr.FindPadByNumber(pl.GetNumber())
        if pr: netmap[pl.GetNetCode()] = pr.GetNet()
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
inside = lambda p: x0 <= p.x <= x1 and y0 <= p.y <= y1
V = lambda p: pcbnew.VECTOR2I(p.x + DX, p.y + DY)

nt = nv = 0
for t in list(b.GetTracks()):
    net = netmap.get(t.GetNetCode())
    if net is None: continue
    if t.GetClass() == "PCB_VIA":
        if not inside(t.GetPosition()): continue
        v = pcbnew.PCB_VIA(b)
        v.SetPosition(V(t.GetPosition()))
        v.SetViaType(t.GetViaType())
        v.SetLayerPair(t.TopLayer(), t.BottomLayer())
        v.SetDrill(t.GetDrillValue())
        try: w = t.GetWidth()
        except TypeError: w = t.GetWidth(pcbnew.F_Cu)
        try: v.SetWidth(w)
        except TypeError: v.SetWidth(pcbnew.F_Cu, w)
        v.SetNet(net); b.Add(v); nv += 1
    elif t.GetClass() == "PCB_TRACK":
        if not (inside(t.GetStart()) and inside(t.GetEnd())): continue
        n = pcbnew.PCB_TRACK(b)
        n.SetStart(V(t.GetStart())); n.SetEnd(V(t.GetEnd()))
        n.SetWidth(t.GetWidth()); n.SetLayer(t.GetLayer())
        n.SetNet(net); b.Add(n); nt += 1

pcbnew.SaveBoard(DST, b)
print("copied", nt, "tracks,", nv, "vias ->", DST)
