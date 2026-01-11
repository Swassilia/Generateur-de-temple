import maya.cmds as cmds
import random 
import math



hauteur=0
taille=45
hauteur_Obj=4
cmds.polyCube(w=50,d=50, h=hauteur_Obj, n="base")
cmds.move(0,2, 0)
#hauteur=cmds.getAttr("polyCube1.height") recupere l'attribut height d'un objet problematique si on a plusieurs objets qu'on crees
print("toit",hauteur,"\n")

#escalier
for i in range(4):
    cmds.polyCube(w=2,d=50/3-2, h=1, n="escalier")
    cmds.move(29-i,.5+i, 0)

##Architecture Tours principales 
#4 etages pour commencer ok
# pilier cylindre autour de chaque ok
#toit=> rectange ou je scale la face du haut 
# pointe=> scale face du haute pui extrude 

## Piliers du bas
for i in [-1,-0.5,0, 0.5, 1]:
   cmds.polyCylinder(h=9, r=.5,name='pillier_bas_000')
   cmds.move(-24.5,  hauteur+4.5, 24.5*i) 
   cmds.polyCylinder(h=9,r=.5, name='pillier_bas_001')
   cmds.move(-24.5*i, hauteur+4.5, -24.5)   
   cmds.polyCylinder(h=9,r=.5, name='pillier_bas_002')
   cmds.move(24.5*i, hauteur+4.5, 24.5)

hauteur_Obj=9
cmds.polyCube(sz=3,w=taille,d=taille, h=hauteur_Obj, n="etage_000")
hauteur_Obj=cmds.getAttr("polyCube6.height")
cmds.polyExtrudeFacet( 'etage_000.f[9]', kft=True, ltz=2)
cmds.polyExtrudeFacet( 'etage_000.f[9]', kft=True)
cmds.scale(0.75, 0.75,0.75,'etage_000.f[9]') 
cmds.move(0,hauteur+hauteur_Obj/2, 0, "etage_000")
hauteur+=hauteur_Obj

    
#Porte
#Face1 je l'extrude vers l'interieur

cmds.polyCube(sz=3,w=50,d=50, h=3, n="base_Haute")
hauteur_Obj=cmds.getAttr("polyCube7.height")
cmds.move(0,hauteur+hauteur_Obj/2, 0)

cmds.polyCylinder(h=hauteur, r=.5,name='pillier_gauche')
cmds.move(26, hauteur/2, 50/6 - 0.4 )
cmds.polyCylinder(h=hauteur, r=.5,name='pillier_droit')
cmds.move(26, hauteur/2, -(50/6 - 0.4 ))

hauteur+=hauteur_Obj
cmds.polyExtrudeFacet( 'base_Haute.f[9]', kft=True, ltz=2)

rayon=60
taille=taille*0.75
for j in range(5):
    print("Cube",hauteur,"\n")
    etage=cmds.polyCube(h=10*0.65, w=taille, d=taille, n="etage_001")[0]
    face= cmds.select(etage+".f[1]")
    cmds.move(0,hauteur+(10*0.65)/2,0, etage, r=True)
    for i in [-1,-0.5,0, 0.5, 1]:
        tmp= (10*0.35)
        cmds.polyCylinder(h=tmp, r=.5,name='pillier_etages')
        cmds.move(-(taille/2+5-j),  hauteur+tmp/2, (taille/2+5-j)*i)
        
        cmds.polyCylinder(h=tmp,r=.5, name='pillier_etages')
        cmds.move((taille/2+5-j), hauteur+tmp/2, -(taille/2+5-j)*i)
        
        cmds.polyCylinder(h=tmp,r=.5, name='pillier_etages')
        cmds.move(-(taille/2+5-j)*i, hauteur+tmp/2, -(taille/2+5-j))

        cmds.polyCylinder(h=tmp,r=.5, name='pillier_etages')
        cmds.move((taille/2+5-j)*i, hauteur+tmp/2, (taille/2+5-j))      
        #Barre de renfort
    cmds.polyCylinder(h=taille+5, r=.4,name='barre_b')
    cmds.move( -(taille/2+5-j),  hauteur+tmp, 0)
    cmds.rotate(90,0,0)
    cmds.polyCylinder(h=taille+5, r=.4,name='barre_h')
    cmds.move(0,  hauteur+tmp,  (taille/2+5-j))
    cmds.rotate(0,0,90)
    cmds.polyCylinder(h=taille+5, r=.4,name='barre_d')
    cmds.move( (taille/2+5-j),  hauteur+tmp, 0)
    cmds.rotate(90,0,0)
    cmds.polyCylinder(h=taille+5, r=.4,name='barre_g')
    cmds.move(0,  hauteur+tmp, -(taille/2+5-j))
    cmds.rotate(0,0, 90)
    ## Piliers des etages
    hauteur+=10*0.65    

    
    print("toit",hauteur,"\n")
    toit_etage=cmds.polyCube(h=5, w=taille+1, d=taille+1, n="toit_etage_001")[0]
    face_bas= cmds.select(toit_etage+".f[3]")#3 face du bas
    cmds.scale(1.4,1,1.4, face_bas)
    cmds.move(0,hauteur+2.5,0, toit_etage)
    hauteur+=5
    taille*=0.75
    

cmds.select(toit_etage+".f[1]")#face du haut
cmds.polyExtrudeFacet(toit_etage+".f[1]", kft=True, ltz=2)
cmds.scale(1.5,2,1.5,toit_etage+".f[1]")
cmds.polyExtrudeFacet(toit_etage+".f[1]", kft=True, ltz=2)
cmds.scale(.5,1.5,.5,toit_etage+".f[1]")
cmds.polyExtrudeFacet(toit_etage+".f[1]", kft=True, ltz=2)
hauteur+=15
cmds.polyTorus(r=1.5, n="symbol")
cmds.rotate( '45deg', 0,'90deg', "symbol")
cmds.move(0,1+5,0,'symbol')
cmds.polyTorus(r=1.5, n="symbol1")
cmds.move(0,1+5,0,'symbol1')
cmds.rotate( '-45deg', 0, '90deg', "symbol1"  )


cmds.polyCone(h=4, r=2, n="support")
cmds.move(0,2,0,'support')
cmds.group( 'symbol','symbol1','support', n='symbol_G' )
cmds.move(0, hauteur, 0, "symbol_G", r=True)

#pots sur les cotés
cmds.polyCylinder(h=4, name='pot_000')
face=cmds.select('pot_000.f[21]')
cmds.scale(1.7,1,1.7, face) 
cmds.move(28, 2, 50/6 - 0.4, 'pot_000')
cmds.polyCylinder(h=4, name='pot_001')
face=cmds.select('pot_001.f[21]')
cmds.scale(1.7,1,1.7, face) 
cmds.move(28, 2,  -(50/6 - 0.4 ), 'pot_001')
cmds.select(ado=True)
cmds.move(-(rayon-30), 0,0,r=True)



#mur exterieur
n_mur=6
wdt = rayon * math.cos(math.radians((180 - 360/n_mur) / 2 ))*2
print(wdt)
for i in range(n_mur):
    angle = (2 * math.pi / n_mur) * i  # angle en radians
    x = math.cos(angle) *rayon     
    z = math.sin(angle) *rayon
    cube = cmds.polyCube(sz=3, h=20,w=2.5,  d=wdt+15, n=f"mur_{i}")[0]
    ornement = cmds.polyCube(h=5,w=10,  d=wdt+15, n=f"ornement_{i}")[0]
    cmds.move(x, 10,z, cube)
    cmds.move(x, 22, z, ornement)
    face=cmds.select(ornement+".f[1]")
    cmds.scale(.4,1,.4, face)      
    cmds.rotate(0, -math.degrees(angle), 0, cube)
    cmds.rotate(0, -math.degrees(angle), 0, ornement)
    

cmds.polyExtrudeFacet("mur_0.f[9]", kft=True, ltz=2)
face=cmds.select("mur_0.f[9]")
cmds.scale(.4,1,.4, face)
cmds.polyExtrudeFacet("mur_0.f[17]", kft=True, ltz=2)
cmds.polyExtrudeFacet("mur_0.f[15]", kft=True, ltz=2)
cmds.group( f'mur_*', f'ornement_*',n='mur_Exterieur' )


cmds.polyPlane(w=150, h=150, n="ground")
