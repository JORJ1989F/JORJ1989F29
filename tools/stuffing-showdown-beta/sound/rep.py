import json
r=json.load(open('res_beds.json')); r=[(k,round(x['I'],1),round(x['max']-x['I'],1),round(x['tp'],1)) for k,l,x in r]
print('n',len(r),'quietest',sorted(r,key=lambda x:x[1])[:5],'\nloudest',sorted(r,key=lambda x:-x[1])[:5]); print('spiky',sorted(r,key=lambda x:-x[2])[:12]); print('peak',max(x[3] for x in r))
r=json.load(open('res_rooms.json')); q=[x['I'] for k,l,x in r]; print('rooms I',min(q),max(q),'peak',max(x['tp'] for k,l,x in r),'gap',max(x['gap'] for k,l,x in r))
r=json.load(open('res_levels.json'))
for lv in (0,2,3): q=[x['I'] for k,l,x in r if l==lv]; print('level',lv,round(min(q),1),round(max(q),1))
