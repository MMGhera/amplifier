import pcbnew
b = pcbnew.GetBoard()
DX, DY = pcbnew.FromMM(75), pcbnew.FromMM(0)   # change 75 to your offset
pairs = {
 "Q1":"Q2","Q3":"Q4","Q5":"Q6","Q7":"Q8","Q9":"Q10","Q11":"Q12","Q13":"Q14","Q15":"Q17","Q16":"Q18",
 "R1":"R2","R3":"R4","R5":"R6","R7":"R8","R9":"R10","R11":"R12","R13":"R14","R15":"R16",
 "R17":"R20","R18":"R21","R19":"R22","R23":"R24","R25":"R26","R27":"R29","R28":"R30","R31":"R32",
 "C1":"C2","C3":"C4","C5":"C6","C7":"C8","C9":"C10","C11":"C12","C13":"C14","C15":"C17",
 "C16":"C18","C19":"C20","C21":"C22","D1":"D2","F3":"F4","F1":"F2","RV2":"RV3"}
for L, R in pairs.items():
    fl, fr = b.FindFootprintByReference(L), b.FindFootprintByReference(R)
    p = fl.GetPosition()
    fr.SetOrientation(fl.GetOrientation())
    fr.SetPosition(pcbnew.VECTOR2I(p.x + DX, p.y + DY))
pcbnew.Refresh()