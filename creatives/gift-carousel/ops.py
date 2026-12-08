import json,sys
C={'Black':'#111111','Offwhite':'#EFEBE0','Purple':'#3B1F4A','Aegean Blue':'#0B3C4E','Iron Grey':'#3A3B3D','Dark Green':'#1E4A2C','Dark Blue':'#1B2238','Beetroot Purple':'#2B091A'}
H=['Black','Purple','Aegean Blue','Iron Grey','Offwhite'];S=['Black','Offwhite','Dark Green','Dark Blue','Beetroot Purple']
P={
'op':('PBgt1HltWLQFPVKM','02','MAHdHK5rzeI','MAHdHPFW7LU','MAHdHP3v2Hk','MAHdHHeGXDI','For the friend who just turned thirty.','OLD PEOPLE','Oversized Hoodie  ·  1,599 EGP','2,150 EGP',H),
'na':('PBzrS4ppVVLWxGlg','03','MAHdHCClNno','MAHdHOKKIhc','MAHdHPhug2Q','MAHdHHlUp3g','For your favourite asshole.','NICEST ASSHOLE','Oversized Sweatshirt  ·  1,499 EGP','1,999 EGP',S),
'ir':('PBPLylXDTnDyDh3H','04','MAHdHEOk7pA','MAHdHCmLAeI','MAHdHPX0q0g','MAHdHAOhdlc','For the one who cancels plans to nap.','INTO-RESTING','Oversized Sweatshirt  ·  1,499 EGP','1,999 EGP',S),
'wf':('PBzjPGzcpH7BSGPR','05','MAHdHHLP-m4','MAHdHBbAI_w','MAHdHLPvPZw','MAHdHElbvfU','For the one who says it anyway.','WORD FILTER','Oversized Hoodie  ·  1,599 EGP','2,150 EGP',H),
'ss':('PBrJZ7Sz0TN7rm8p','06','MAHdHJXiGkY','MAHdHJPS-qI','MAHdHEKnrSQ','MAHdHH8gBVI','New year. Same resolution.','SAME SHIT DIFFERENT YEAR','Oversized Sweatshirt  ·  1,499 EGP','1,999 EGP',S),
'fl':('PB4mXkmMYrMBR9C0','07','MAHdHKZFXcg','MAHdHIYljiE','MAHdHOzHVV4','MAHdHCI2TI0','For the one who brings their own.',"DON'T ASK",'Thermal Flask  ·  550 EGP','750 EGP',['Black']),
}
def circ(pid,top,left,d,col,stroke=None):
    o={"type":"insert_shape","page_id":pid,"top":top,"left":left,"width":d,"height":d,"path":"M15 0 A15 15 0 1 1 15 30 A15 15 0 1 1 15 0 Z","view_box_width":30,"view_box_height":30,"color":col}
    if stroke:o.update(stroke_color=stroke,stroke_weight=1)
    return o
def page(k):
    pid,n,hero,cov,t1,t2,h,name,line,was,cols=P[k]
    ops=[circ(pid,74,72,16,'#FBCD06'),
     {"type":"add_text","page_id":pid,"text":"MOCKERS","top":64,"left":100,"width":300},
     {"type":"add_text","page_id":pid,"text":f"GIFT GUIDE   {n} / 08","top":64,"left":608,"width":400},
     {"type":"insert_fill","page_id":pid,"asset_type":"image","asset_id":hero,"alt_text":f"{name} main photo","top":150,"left":72,"width":540,"height":900},
     {"type":"add_text","page_id":pid,"text":h,"top":150,"left":652,"width":360},
     {"type":"insert_fill","page_id":pid,"asset_type":"image","asset_id":cov,"alt_text":f"{name} design","top":420,"left":652,"width":356,"height":356},
     {"type":"insert_fill","page_id":pid,"asset_type":"image","asset_id":t1,"alt_text":f"{name} colour 2","top":800,"left":652,"width":166,"height":250},
     {"type":"insert_fill","page_id":pid,"asset_type":"image","asset_id":t2,"alt_text":f"{name} colour 3","top":800,"left":842,"width":166,"height":250},
     {"type":"insert_shape","page_id":pid,"top":1097,"left":72,"width":936,"height":8,"path":"M0 3 H936 V5 H0 Z","view_box_width":936,"view_box_height":8,"color":"#CFCAC0"},
     {"type":"add_text","page_id":pid,"text":name,"top":1124,"left":72,"width":560},
     {"type":"add_text","page_id":pid,"text":line,"top":1162,"left":72,"width":560},
     {"type":"add_text","page_id":pid,"text":was,"top":1204,"left":72,"width":300},
     {"type":"add_text","page_id":pid,"text":f"{len(cols)} COLOURS" if len(cols)>1 else "MATTE BLACK","top":1124,"left":708,"width":300},
     {"type":"add_text","page_id":pid,"text":"mockers.shop","top":1266,"left":72,"width":300}]
    m=len(cols)
    for i,c in enumerate(cols):
        ops.append(circ(pid,1172,1008-(m-i)*30-(m-1-i)*14,30,C[c],'#BDB8AE'))
    return ops
print(json.dumps(page(sys.argv[1])))
