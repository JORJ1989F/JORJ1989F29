# The plush cast of Post Beta: every person in the original becomes a stuffed animal that suits them.
# Named characters keep their names, colours and signature clothes and props. Produced by Jack Orville Rose Jr.
import json, os
SP = {
 'fox':      dict(ears='pointed', earh=.36, snout=[.14, .26, .11], point=.75, tail='bushy', inner='#f3c8b0', eartip='#2a1c18', nose='#2a1c18', eyes=1.1),
 'hare':     dict(ears='long', earh=.62, snout=[.15, .12, .1], tail='pom', inner='#f2b8c0', nose='#d98a96', teeth=1),
 'rabbit':   dict(ears='lop', earh=.5, snout=[.15, .12, .1], tail='pom', inner='#f2b8c0', nose='#d98a96'),
 'mouse':    dict(ears='round', earr=.17, snout=[.12, .16, .1], point=.5, tail='thin', inner='#f2b8c0', nose='#e8909a', whiskers='#2a1c18'),
 'marmot':   dict(ears='tiny', snout=[.17, .14, .12], tail='thick', nose='#2a1c18', teeth=1, cheeks=1),
 'squirrel': dict(ears='tufted', snout=[.12, .14, .1], point=.4, tail='big', nose='#2a1c18'),
 'otter':    dict(ears='tiny', snout=[.19, .13, .12], tail='thick', nose='#2a1c18', whiskers='#f0ead8'),
 'walrus':   dict(ears='none', snout=[.22, .14, .14], tusks=1, nose='#2a1c18', whiskers='#e8e0d8'),
 'cat':      dict(ears='pointed', earh=.26, snout=[.12, .09, .08], tail='thin', inner='#f2b8c0', nose='#e8909a', whiskers='#2a1c18'),
 'dog':      dict(ears='floppy', earh=.34, snout=[.16, .16, .12], tail='pom', nose='#2a1c18'),
 'sheep':    dict(ears='side', snout=[.15, .1, .11], tail='pom', nose='#6a4a4a'),
 'goat':     dict(ears='side', snout=[.13, .16, .12], horns='nub', tail='pom', nose='#4a3a3a'),
 'beaver':   dict(ears='tiny', snout=[.17, .13, .12], tail='flat', nose='#2a1c18', teeth=1),
 'toad':     dict(ears='none', snout=[0, 0, 0], head=[.56, .46, .38], eyez=.2, eyex=.22, nose='#3a5a30', nosesize=[.02, .01, .01], blush=False),
 'pig':      dict(ears='side', snout=[.13, .07, .1], nose='#e8909a', nosesize=[.09, .03, .07], tail='curly'),
 'warthog':  dict(ears='side', snout=[.14, .1, .11], nose='#6a4a4a', nosesize=[.09, .03, .07], tusks=1, tail='thin'),
 'possum':   dict(ears='round', earr=.12, snout=[.12, .2, .1], point=.6, tail='thin', inner='#2a2a2a', nose='#e8909a'),
 'hamster':  dict(ears='round', earr=.11, snout=[.12, .1, .09], cheeks=1, tail='none', nose='#e8909a'),
 'mole':     dict(ears='none', snout=[.12, .18, .1], point=.4, nose='#e8909a', nosesize=[.07, .05, .05], eyes=.7),
 'raccoon':  dict(ears='round', earr=.13, snout=[.12, .16, .1], point=.5, tail='ringed', nose='#2a1c18'),
 'weasel':   dict(ears='round', earr=.1, snout=[.12, .15, .1], point=.4, tail='thick', nose='#2a1c18'),
 'rat':      dict(ears='round', earr=.14, snout=[.12, .2, .1], point=.6, tail='thin', inner='#f2b8c0', nose='#e8909a', whiskers='#2a1c18'),
 'jackal':   dict(ears='pointed', earh=.42, snout=[.13, .24, .1], point=.7, tail='bushy', inner='#f3d0b0', nose='#2a1c18'),
 'bear':     dict(ears='round', earr=.14, snout=[.16, .13, .12], tail='pom', nose='#2a1c18'),
 'deer':     dict(ears='side', snout=[.13, .14, .11], horns='nub', tail='pom', nose='#2a1c18'),
 'badger':   dict(ears='round', earr=.1, snout=[.13, .15, .1], point=.4, tail='pom', nose='#2a1c18'),
}
def mk(species, **kw):
    d = dict(species=species); d.update(SP[species]); d.update(kw); return d

C = {}
# ---- the heroes
posy = dict(fur='#d9662a', belly='#fbefe0', muzzle='#fbefe0', face='#fbefe0', tailtip='#fbefe0', legs='#23424d', boot='#b8382c', paw='#2a1c18', bag='#8b4a35', tool='mallet', toolhead='#e0a83a', coatlen=.55)
C['posy-rudd'] = mk('fox', **posy, coat='#f2b72e', trim='#17595a', btn='#17595a', hat='post', hatc='#17595a', hatband='#124747', badge='#e0553a', scarf='#17595a')
C['posy-round-captain'] = mk('fox', **posy, coat='#2f7d52', trim='#e8b440', btn='#e8b440', hat='post', hatc='#2c5f9a', hatband='#1f4470', badge='#f6c445', scarf='#e8742a', cape='#c8a040', capein='#2c5f9a')
C['posy-carillon-courier'] = mk('fox', **dict(posy, toolhead='#f0d060'), coat='#f4f0e6', trim='#3a6ac0', btn='#e8b440', hat='post', hatc='#f4f0e6', hatband='#3a6ac0', badge='#f6c445', scarf='#3a6ac0', cape='#3a6ac0', capein='#f4f0e6', feather='#cfe4ff')
C['mirror-posy'] = mk('fox', **dict(posy, fur='#6a62b8', belly='#b8b4e8', muzzle='#b8b4e8', face='#b8b4e8', tailtip='#b8b4e8', legs='#3a3470', boot='#4a4290', bag='#4a4290', toolhead='#8a82d0'), coat='#7a76c8', trim='#3a3470', btn='#3a3470', hat='post', hatc='#3a3470', hatband='#2a2560', badge='#8a82d0', scarf='#3a3470')
iola = dict(fur='#f4f0ea', belly='#fbf8f2', muzzle='#fbf8f2', glasses='#d8a84a', tool='gavel', toolc='#8a5a34', coatlen=1.0, boot='#5a3a2a', bun='#fbf8f2')
C['iola-fenn'] = mk('hare', **iola, coat='#7a3a9a', trim='#f0e6c8', btn='#e8b440', scarf='#f0e6c8')
C['iola-high-judge'] = mk('hare', **iola, coat='#2c4f9a', trim='#e8b440', btn='#e8b440', scarf='#f0e6c8', cape='#a03030')
C['iola-last-word'] = mk('hare', **iola, coat='#f4f0e6', trim='#8a5ac0', btn='#e8b440', scarf='#8a5ac0', cape='#8a5ac0', hat='crown')
# ---- the friends who join
tock = dict(fur='#9a9aa4', belly='#e0dcd8', muzzle='#e0dcd8', inner='#f2b8c0', glasses='#d8a84a', moustache='#f0ece6', tool='clockstaff', coatlen=.5, boot='#3a2a22', hat='top')
C['bramwell-tock'] = mk('mouse', **tock, coat='#8a6a48', trim='#c8a060', btn='#e8b440', hatc='#7a5a3a', hatband='#d0b080', toolhead='#b0b0b8')
C['bramwell-tock-2'] = mk('mouse', **tock, coat='#3a6a9a', trim='#c8a060', btn='#e8b440', hatc='#2c4a6a', hatband='#d0b080', toolhead='#c8c8d0', cape='#2c4a6a')
C['bramwell-tock-3'] = mk('mouse', **tock, coat='#4a3a7a', trim='#e8b440', btn='#e8b440', hatc='#3a2c5a', hatband='#5ad0c0', toolhead='#e8b440', cape='#e8b440', capein='#4a3a7a')
marla = dict(fur='#8a5a3a', belly='#d8b090', muzzle='#d8b090', tool='pick', coatlen=.4, boot='#3a2a22', hat='helmet', scarf='#3a8ad0', legs='#4a3a30', belt='#5a3a2a')
C['marla-flint'] = mk('marmot', **marla, coat='#c86a2a', trim='#8a4a20', btn='#3a2a22', hatc='#e8a830')
C['marla-flint-2'] = mk('marmot', **marla, coat='#a04030', trim='#6a2a20', btn='#e8b440', hatc='#d84a30', cape='#6a4a40')
C['marla-flint-3'] = mk('marmot', **dict(marla, scarf='#5ad0c0'), coat='#3a4a7a', trim='#e8b440', btn='#e8b440', hatc='#f0a040', cape='#e8742a', capein='#3a4a7a')
wren = dict(fur='#d8702a', belly='#f6e0c0', muzzle='#f6e0c0', tuft='#c04a1a', tool='bow', coatlen=.45, boot='#5a3a22', hat='cap', legs='#5a4a30', belt='#6a4a2a')
C['wren-hollow'] = mk('squirrel', **wren, coat='#5a9a3a', trim='#3a6a2a', btn='#d8b060', hatc='#3a6a3a', feather='#d84a2a', scarf='#d8b040')
C['wren-hollow-2'] = mk('squirrel', **wren, coat='#3a7a5a', trim='#d8b060', btn='#d8b060', hatc='#2a5a4a', feather='#e8c040', scarf='#e8c040', cape='#5a4a30')
C['wren-hollow-3'] = mk('squirrel', **wren, coat='#d8a040', trim='#8a5a2a', btn='#f0e0a0', hatc='#e07a2a', feather='#f4f0e6', scarf='#f4f0e6', cape='#d8702a')
salt = dict(fur='#6a4a3a', belly='#c8a888', muzzle='#c8a888', tool='cutlass', coatlen=.55, boot='#2a1c18', hat='captain', legs='#2a2a3a', belt='#5a3a2a')
C['captain-saltash'] = mk('otter', **salt, coat='#2c4f8a', trim='#e8b440', btn='#e8b440', hatc='#1f2f4a', hatband='#e8b440')
C['captain-saltash-2'] = mk('otter', **salt, coat='#2c3f6a', trim='#e8b440', btn='#e8b440', hatc='#8a2a30', hatband='#e8b440', cape='#8a2a30')
C['captain-saltash-3'] = mk('otter', **salt, coat='#f4f0e6', trim='#2c4f8a', btn='#e8b440', hatc='#1f2f4a', hatband='#5ad0e0', cape='#2c3f6a', capein='#5ad0e0')
jun = dict(fur='#c8a878', belly='#f4e8d0', muzzle='#f4e8d0', tool='staff', coatlen=.85, boot='#3a2a22', hat='witch')
C['juniper-moss'] = mk('rabbit', **jun, coat='#7a4a9a', trim='#f0e6c8', btn='#f0e6c8', hatc='#4a8a3a', hatband='#d8b040', gem='#8fe08a', feather=None)
C['juniper-moss-2'] = mk('rabbit', **jun, coat='#3a6aa0', trim='#e8b440', btn='#e8b440', hatc='#3a4a9a', hatband='#e8b440', gem='#5ad0f0')
C['juniper-moss-3'] = mk('rabbit', **jun, coat='#3a3a6a', trim='#b08ad0', btn='#b08ad0', hatc='#6a3a9a', hatband='#5ad090', gem='#d090f0', cape='#2a2a4a')
# ---- neighbours
C['postmaster-tarry'] = mk('walrus', fur='#a08a78', belly='#d8c8b8', muzzle='#e8e0d8', coat='#17595a', trim='#e8b440', btn='#ffc845', coatlen=.6, hat='post', hatc='#17595a', hatband='#124747', badge='#e8b440', boot='#2a1c18', height=1.05)
C['junior'] = mk('cat', fur='#e08a3a', belly='#fbefe0', muzzle='#fbefe0', coat='#17595a', trim='#124747', btn='#e8b440', coatlen=.5, hat='post', hatc='#17595a', hatband='#124747', badge='#e0553a', bag='#8b4a35', boot='#3a2a22', tail='thin', tailc='#e08a3a', height=.95)
C['council-clerk'] = mk('dog', fur='#c8b8a0', belly='#f0e8dc', muzzle='#f0e8dc', earc='#8a6a50', glasses='#d8a84a', coat='#7a4aa0', trim='#f0e6c8', btn='#e8b440', coatlen=1.0, tool='book', toolc='#3a5a9a', boot='#3a2a22')
C['mrs-wick'] = mk('bear', fur='#a8683a', belly='#e8c8a0', muzzle='#e8c8a0', coat='#e07a9a', trim='#fbf6ea', btn='#fbf6ea', coatlen=.9, apron='#fbf6ea', tool='basket', boot='#5a3a2a', bun='#7a4a2a')
C['tilly'] = mk('sheep', fur='#f4efe6', belly='#fbf8f2', muzzle='#3a3030', inner='#e8a0a0', wool='#fbf8f2', coat='#7ad04a', trim='#4a9a2a', btn='#f6c445', coatlen=.7, boot='#8a3a4a', height=.9, hairtuft='#f8b0c0')
C['stagehand'] = mk('cat', fur='#2a2a30', belly='#4a4a54', muzzle='#4a4a54', inner='#e8909a', coat='#2a2a30', trim='#4a4a54', btn='#e8b440', coatlen=.4, legs='#2a2a30', boot='#1a1a1a', tool='rapier', whiskers='#e0e0e0')
C['mayor-of-cockle-bay'] = mk('goat', fur='#f0ece6', belly='#fbf8f2', muzzle='#fbf8f2', beard='#fbf8f2', coat='#3a7ac0', trim='#e8b440', btn='#e8b440', coatlen=.6, hat='top', hatc='#2c4f8a', hatband='#d84a30', boot='#2a1c18', scarf='#e8b440', height=1.05)
C['ferryman'] = mk('beaver', fur='#8a5a34', belly='#c89a6a', muzzle='#c89a6a', coat='#f4f0e6', stripes='#3a6ab0', coatlen=.45, hat='cap', hatc='#3a5aa0', scarf='#d84a30', legs='#3a3a5a', boot='#2a1c18')
C['mother-haggle'] = mk('toad', fur='#7ab05a', belly='#c8e0a0', muzzle='#c8e0a0', coat='#9a6ac8', trim='#f0e6c8', btn='#f0e6c8', coatlen=.85, apron='#c8a8e0', bun='#f4f0ea', boot='#3a2a22')
snips = dict(fur='#f0a8a8', belly='#f8c8c8', muzzle='#f8c8c8', inner='#e08a8a', coat='#5ab04a', trim='#3a7a2a', btn='#f6c445', coatlen=.45, apron='#8a5a3a', hat='boater', hatc='#e8c070', hatband='#e05a4a', tool='can', toolc='#5aa0b8', boot='#3a2a22')
C['gardener-snips'] = mk('pig', **snips)
C['gardener-snips-fight'] = mk('pig', **snips)
C['shopkeeper'] = mk('hamster', fur='#d89a5a', belly='#fbefe0', muzzle='#fbefe0', coat='#d8742a', trim='#8a4a20', btn='#3a2a22', coatlen=.6, apron='#8a5a3a', boot='#3a2a22')
C['gambler'] = mk('dog', fur='#c8c4bc', belly='#f0ece6', muzzle='#f0ece6', earc='#9a968e', beard='#f4f0ea', moustache='#f4f0ea', coat='#c03030', trim='#e8b440', btn='#e8b440', coatlen=.55, hat='top', hatc='#2a2a2a', hatband='#d84a30', tool='cane', boot='#1a1a1a')
C['the-tollmaster'] = mk('warthog', fur='#8a7a70', belly='#b8a8a0', muzzle='#b8a8a0', inner='#c08a8a', glasses='#d8a84a', coat='#2a2a30', trim='#4a4a54', btn='#e8b440', coatlen=.85, scarf='#d84a30', tool='umbrella', toolc='#6a6a74', boot='#1a1a1a', height=1.08)
C['bog-witch'] = mk('possum', fur='#a8a8b0', belly='#e8e4e0', muzzle='#e8e4e0', coat='#3a2a4a', trim='#5ad090', btn='#5ad090', coatlen=.9, hat='witch', hatc='#5a3a8a', hatband='#5ad090', tool='wand', boot='#2a1c18')
town = [('rabbit', '#e8c8b0', '#e07a9a', 'basket'), ('cat', '#9a9aa4', '#3a6ac0', 'basket'), ('squirrel', '#a8683a', '#e07a3a', None), ('sheep', '#f4efe6', '#3ab08a', None),
        ('bear', '#6a4a3a', '#9a5ac8', 'book'), ('dog', '#e8c070', '#3aa0d8', 'basket'), ('deer', '#c08a5a', '#e8b030', None), ('mouse', '#a87a5a', '#8ad040', None),
        ('pig', '#f0b0b0', '#e86a9a', 'basket'), ('badger', '#8a8a90', '#3a6ad0', None), ('otter', '#7a5a40', '#e8742a', None), ('hamster', '#e8b880', '#3ab08a', None)]
for i, (sp, fur, coat, tool) in enumerate(town):
    d = dict(fur=fur, belly='#fbf3e8', muzzle='#fbf3e8', coat=coat, trim='#fbf6ea', btn='#fbf6ea', coatlen=.5 + .1 * (i % 4), boot='#4a3a2a', scarf=['#f0d040', None, '#d8b040', None, None, '#fbf6ea', '#e07a3a', None, None, '#fbf6ea', '#3ad0c0', None][i])
    if tool: d['tool'] = tool
    if sp == 'sheep': d['wool'] = '#fbf8f2'
    if sp == 'badger': d['stripe'] = '#fbf8f2'
    if i in (1, 5, 9): d['apron'] = '#fbf6ea'
    C['townsperson-%02d' % (i + 1)] = mk(sp, **d)
# ---- foes who were people
C['storm-wizard'] = mk('sheep', fur='#f0ece6', belly='#fbf8f2', muzzle='#d8d0c8', wool='#fbf8f2', horns='curl', hornc='#c8b090', beard='#fbf8f2', coat='#2c4fb0', trim='#e8b440', btn='#e8b440', coatlen=1.0, hat='wizard', hatc='#2c4fb0', hatband='#e8b440', tool='wand', boot='#3a2a22')
C['tunnel-miner'] = mk('mole', fur='#5a5050', belly='#8a7a74', muzzle='#e8a0a0', beard='#c8c0b8', coat='#5a7aa0', trim='#3a4a6a', btn='#3a2a22', coatlen=.45, apron='#8a6a4a', hat='helmet', hatc='#e8b440', tool='pick', boot='#2a1c18')
C['parcel-thief'] = mk('raccoon', fur='#8a8a90', belly='#d8d8dc', muzzle='#e8e8ea', mask='#2a2a30', tailc='#8a8a90', tailtip='#2a2a30', coat='#f4f0e6', stripes='#2a2a30', coatlen=.4, hat='beret', hatc='#2a2a30', tool='club', legs='#2a2a30', boot='#1a1a1a')
C['hedge-bandit'] = mk('weasel', fur='#a8682a', belly='#f4e0c0', muzzle='#f4e0c0', coat='#3a7a3a', trim='#2a5a2a', btn='#3a2a22', coatlen=.4, hat='beret', hatc='#d83a2a', scarf='#d83a2a', tool='dagger', boot='#3a2a22', belt='#5a3a2a')
C['rope-pirate'] = mk('rat', fur='#7a6a5a', belly='#c8b8a8', muzzle='#c8b8a8', beard='#2a2220', coat='#f4f0e6', stripes='#d84a30', coatlen=.45, hat='boater', hatc='#2a2a2a', hatband='#e8b440', tool='dagger', boot='#2a1c18', belt='#5a3a2a')
C['dust-raider'] = mk('jackal', fur='#d8a868', belly='#f4e8d0', muzzle='#f4e8d0', coat='#f0e0c0', trim='#c89a5a', btn='#8a5a34', coatlen=.85, hat='turban', hatc='#f4ecd8', hatband='#e8dcc0', scarf='#d8742a', tool='dagger', boot='#5a3a22')
C['matinee-usher'] = mk('mouse', fur='#b8a0c8', belly='#ece0f4', muzzle='#ece0f4', coat='#8a4ac8', trim='#e8b440', btn='#e8b440', coatlen=.35, hat='bellhop', hatc='#8a4ac8', hatband='#e8b440', tool='lantern', boot='#2a1c18', height=.85)
C['angry-usher'] = mk('dog', fur='#c8a078', belly='#f0e0cc', muzzle='#f0e0cc', earc='#8a6040', coat='#c02a4a', trim='#e8b440', btn='#e8b440', coatlen=.35, hat='bellhop', hatc='#c02a4a', hatband='#e8b440', tool='cane', toolc='#e8b440', boot='#2a1c18')
C['the-registrar'] = mk('sheep', fur='#f4f0ea', belly='#fbf8f2', muzzle='#e8d8d0', wool='#fbf8f2', glasses='#d8a84a', coat='#9a2a3a', trim='#f0e6c8', btn='#e8b440', coatlen=.6, hat='top', hatc='#c03a3a', hatband='#2a2a2a', tool='stamp', boot='#2a1c18', height=1.1)

if __name__ == '__main__':
    os.makedirs('specs', exist_ok=True)
    for k, v in C.items():
        v = {a: b for a, b in v.items() if b is not None}; json.dump(v, open('specs/%s.json' % k, 'w'), indent=0)
    print(len(C), 'specs')
