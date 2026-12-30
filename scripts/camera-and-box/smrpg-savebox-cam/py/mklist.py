W=dict(U='Up',D='Down',L='Left',R='Right')
h=lambda s:', '.join(W[c] for c in s)
A=[ # name, room, holds text, jump dir, when, camera, tests
('Mushroom Kingdom inn (before Croco)','031',h('RUL'),'U',0,'63 / 537','14 of 14'),
('Mushroom Kingdom inn (during Mack)','1E5',h('RUDU'),'U',0,'59.94 / 538','16 of 16'),
('Mushroom Kingdom inn (later visits)','1ED',h('RUL'),'U',0,'63 / 537','14 of 14'),
('Mushroom Castle, Toadstool\'s room','148',h('RLU'),'U',0,'-46 / 369','14 of 14'),
('Bandit\'s Way','04C',h('DUD'),'L',0,'55 / 282.94','29 of 46, something got in the way in 17, most likely enemies'),
('Kero Sewers entrance','03E',h('RUL'),'U',0,'92 / 521','16 of 16'),
('Kero Sewers before Belome','12D',h('RLUD')+' (beat the three ghosts first)','L',0,'171 / 540.94','20 of 20'),
('Midas River','043',h('RULUDLUR'),'R',0,'560 / 127','44 of 44'),
('Tadpole Pond','04A',h('DRURD'),'R',0,'480 / 119.94','12 of 12'),
('Rose Town inn, upstairs (during Bowyer)','05F',h('DLU'),'U',0,'-43 / 204','14 of 14'),
('Rose Town inn, upstairs (later visits)','060',h('DLU'),'U',0,'-43 / 204','14 of 14'),
('Forest Maze','0E3','Right, Up (out the exit), Down (back in), Down, Left','L',0,'235 / 85.94','12 of 12'),
('Mario\'s Pad','010',h('ULDU'),'R',0,'48 / 165','16 of 16'),
('Yo\'ster Isle','021',h('RUDU'),'R',0,'27.94 / 3','14 of 14'),
('Moleville inn','151','Down (out the door), Up (back in), short tap Up, Left, Up, Right','R',0,'-91 / -5','12 of 13'),
('Moleville Mines, Bob-omb room','120',h('LDURUDLD'),'D',0,'565 / 720.94','14 of 14'),
('Booster Tower, three yellow platforms','0C7',h('RULR'),'U',0,'613 / 515','14 of 14'),
('Booster Tower, small room','0C9','Left, Up (out the back door), Down (back in), Down','D',1,'816 / 832.94','40 of 40'),
('Marrymore inn','007',h('LU'),'R',0,'35.94 / 283','14 of 14'),
('Marrymore Chapel','099',h('LULRURU'),'L',0,'475 / -4','31 of 34'),
('Seaside Town inn (during Yaridovich)','0D1',h('RDUL'),'U',0,'31 / 201','14 of 14'),
('Seaside Town inn (later visits)','131',h('RUDUL'),'U',0,'31 / 201','14 of 14'),
('Sea','084',h('RLDU'),'L',0,'175 / 700','14 of 14'),
('Sunken Ship, near the entrance','0A4',h('DRU'),'L',0,'313.94 / -4','14 of 14'),
('Sunken Ship, crates and green switches','0B0','Right (out the door), Left (back in), Left again and let go in front of the crates before you reach the box, Up into the corner','U',2,'494 / -16','48 of 48'),
('Sunken Ship, Hidon\'s room','0B8',h('RU'),'D',0,'767.94 / 816','14 of 14'),
('Land\'s End, first area','089',h('RDU'),'L',0,'-53 / 164','14 of 14'),
('Land\'s End, rotating flowers','08D',h('RLUDU'),'L',0,'-1 / 260','14 of 14'),
('Land\'s End desert','13D',h('DLDUR'),'R',0,'35.94 / 27','16 of 16'),
('Bean Valley, piranha pipes','0FB',h('RL'),'U',0,'99 / 0','14 of 14'),
('Nimbus Land inn','157','Down, Right (out the door), Left (back in), Up','L',0,'27 / 524','28 of 28'),
('Nimbus Castle, right of the four-way path','070',h('RUL'),'U',0,'511 / -23','14 of 14'),
('Nimbus Castle, Room Key 1 room','19E','Left (out), Right (back in), Right, Up, Left','U',0,'799 / 489','28 of 28'),
('Nimbus Castle, path after the throne room','19B','Down (out), Left (back in), Left, Up','R',0,'229 / 859','29 of 29'),
('Barrel Volcano, first box','16E',h('RULURD'),'L',0,'313.94 / 310.94','14 of 14'),
('Barrel Volcano, after Hino Mart','183',h('LDU'),'R',0,'19.94 / 83','14 of 14'),
('Bowser\'s Keep, Croco\'s shop','1C4',h('RUDLRDU'),'L',0,'283 / 588','14 of 14'),
('Bowser\'s Keep, tall room','1C0',h('LULDU'),'L',0,'-33 / 244','14 of 14'),
('Smithy\'s Factory, first area','1B1',h('RDLRU'),'U',0,'-28.06 / 601','14 of 14'),
('Smithy\'s Factory, area 5','0ED',h('LUD'),'D',0,'319 / 116','12 of 12'),
('Smithy\'s Factory, area 14','1FC',h('LUD'),'D',0,'319 / 116','12 of 12'),
('Factory Grounds','1D8',h('RUDL'),'L',3,'57 / 571','20 of 20'),
]
import pickle
O,_=pickle.load(open('../out/boxes.pkl','rb')); S={'%03X'%o['room'] for o in O}; assert S=={a[1] for a in A},(S^{a[1] for a in A}); assert len(A)==42
T=['starts to come down','reaches its highest point (up to about 0.3 seconds before it comes down)','has just started to come down (not earlier)','reaches its highest point (at most 10 frames before it comes down)']
o=['# Same camera at every save box (Super Mario RPG, JP 1.0)','',
'Every setup only uses Up, Down, Left and Right. Tested in emulators only (Snes9x, and BizHawk for 7 of them), not on a console yet.','',
'1. **Start:** jump into the box, then leave the save menu with B. Mario lands on the same spot each time.',
'2. **Hold** each direction in the list until Mario stops walking. Walk, don\'t hold Y.',
'3. **Jump:** keep holding the last direction shown and press B just as the box starts to come down (from 4 frames before to 10 frames after). Three boxes have a different moment, marked with *.','',
'"Out" means keep holding until Mario leaves the room, "back in" means walk back the way he came.','',
'| Save box | Hold | Jump with | Same camera in tests |','|---|---|---|---|']
for n,r,t,d,w,c,q in A: o.append('| %s | %s | %s + B%s | %s |'%(n,t,W[d],'*' if w else '',q))
o+=['','**\\* Different jump moment**','']+['- %s: press B when the box %s.'%(a[0],T[a[4]]) for a in A if a[4]]
o+=['','**Good to know**','','- Bandit\'s Way: if an enemy touches Mario, start again.','- Marrymore Chapel: in 3 of 34 tries Mario missed the box. Start again if that happens.','- The room in your game can look different later in the story (people standing elsewhere). Then a setup may not fit.','- Most boxes had only 12 to 48 tries, each with random, uneven timing. A rare miss could still be there.','- For some rooms I had no real save, so I put Mario there by editing a save. The walking and the jump were buttons only.','','**Camera numbers, for checking in an emulator (x / y)**','','| Save box | Room | Camera |','|---|---|---|']+['| %s | %s | %s |'%(a[0],a[1],a[5]) for a in A]
open('../guide/all_42_save_boxes.md','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n'); print(len(o))
