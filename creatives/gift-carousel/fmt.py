import json,sys
# args: page_id then 8 text element ids in add order, then rule id
pid,*ids=sys.argv[1:]; t=ids[:8]; rule=ids[8]
L=lambda i:f"{pid}-{i}"
S=[(dict(font_size=20,font_weight="bold",color="#141414")),
   (dict(font_size=20,color="#141414",text_align="end")),
   (dict(font_size=60,color="#141414",line_height=1.1)),
   (dict(font_size=24,font_weight="bold",color="#141414")),
   (dict(font_size=26,color="#141414")),
   (dict(font_size=22,color="#9A958C",strikethrough="strikethrough")),
   (dict(font_size=19,color="#6D685F",text_align="end")),
   (dict(font_size=19,color="#6D685F"))]
ops=[{"type":"format_text","locator_id":L(i),"formatting":f} for i,f in zip(t,S)]
if rule!="-": ops.append({"type":"resize_element","locator_id":L(rule),"width":936,"height":2})
print(json.dumps(ops))
