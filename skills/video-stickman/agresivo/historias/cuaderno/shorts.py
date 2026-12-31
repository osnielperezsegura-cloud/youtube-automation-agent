"""Shorts de «El cuaderno»: cada uno abre una pregunta y corta antes de la respuesta, que esta en el video largo.
tramos: segundos del video largo. musica: (acorde, segundo del short). calma: tramos del short sin bateria. marco: toma, [centro x, ancho visible, y en pantalla]. quita/extra: rotulos que sobran o que se anaden por toma."""
AV='HISTORIA COMPLETA EN EL CANAL'
MARCO=dict(nombre=[1230,1180,1000],pag1=[960,1660,900],dice=[1150,1240,1000],abuelo0=[1290,960,960],listo=[985,1790,880],pasa=[960,1640,900],falta=[1100,1300,950],nota3=[960,1660,985],abre3=[1010,1420,900],deja=[930,1180,930],lento=[790,1150,930],papel8=[1010,1420,900])
SHORTS=dict(
 # sin «Y mas abajo, subrayado»: la hoja se quedaba vacia
 nombre=dict(tramos=[(.12,11.95),(117.95,121.25),(126.23,131.95)],gancho=['TIENE TU','NOMBRE'],gancho_t=1.0,adelanta=dict(cae=.75),marco=MARCO,
  extra=dict(dice=[['LA PRIMERA HOJA',0,.05]],listo=[['LA ÚLTIMA HOJA',1,1.95]],siguiente=[['¿QUÉ PALABRA?',1,1.45]]),aviso=dict(t=8.2,txt=AV),
  musica=[('Dm',0),('Am',5),('F',10),('Em',12),('Dm',15.2)],calma=[(15.2,30)]),
 # sin las presentaciones de la panadera, el cartero y don Anselmo: quien no vio el largo no los conoce
 voz=dict(tramos=[(162.8,165.8),(171.75,190.75)],gancho=['TODOS TE','ESPERABAN'],gancho_t=1.1,marco=MARCO,aviso=dict(t=12.2,txt=AV),
  musica=[('F',0),('C',3),('Em',6.4),('Dm',12.8),('Am',18.4)],calma=[(6.4,12.8)]),
 pan=dict(tramos=[(55.12,73.3),(116.12,121.25)],gancho=['EL JUEGO DE','TU ABUELO'],gancho_t=2.0,quita=['SHHH...'],marco=MARCO,
  extra=dict(nota3=[['EL CUADERNO',0,.05],['DE TU ABUELO',1,.2]],listo=[['Y MÁS ABAJO...',1,.15]]),aviso=dict(t=7.9,txt=AV),
  musica=[('C',0),('Am',4.3),('F',7.8),('Em',11.6),('F',15.1),('Em',18.2),('Dm',21.8)],calma=[(11.6,18.2)]))
