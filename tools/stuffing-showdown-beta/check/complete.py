# writes COMPLETENESS.md: which arenas and parts are done. Produced by Jack Orville Rose Jr.
import json,re,sys
B='/home/claude/jorj1989f29/games/stuffing-showdown-beta/'
st=json.load(open('/home/claude/work/status.json'));rs=open('/home/claude/work/rooms.txt').read().split()
nm=json.loads(json.loads(open('/tmp/names.json').read()));nm.update(night='Night Kitchen',diner='Retro Diner',haunted='Haunted Pantry',space='Space Galley',c0='Chapter 1 kitchen',c1='Chapter 2 kitchen',c2='Chapter 3 freezer',c3='Chapter 4 cupcake room',c4='Final chapter hall')
fin=set(st['finished']);chk=set(st['checked'])
L=['# How complete is Stuffing Showdown Beta?','','Produced by Jack Orville Rose Jr.','',f"**Level: {st['level']}**",'',st['note'],'','## Parts','','| Part | Where it stands |','| --- | --- |']+[f'| {a} | {b} |' for a,b in st['parts']]
L+=['',f'## Arenas: {len(rs)} in all, {len(fin)} finished, {len([r for r in rs if r in chk and r not in fin])} rebuilt and looked at, {len([r for r in rs if r not in chk and r not in fin])} rebuilt but not looked at yet','','| Arena | Key | Where it stands |','| --- | --- | --- |']+[f"| {nm.get(r,r)} | {r} | {'Finished' if r in fin else 'Rebuilt, last checks to do' if r in chk else 'Rebuilt, not looked at yet'} |" for r in rs]
L+=['','## Carrying on with this work','',st['carry']]
open(B+'COMPLETENESS.md','w').write('\n'.join(L)+'\n');print(len(rs),len(fin),len(chk))
