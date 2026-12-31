"""Shorts de «El cuaderno»: cada uno abre una pregunta y corta antes de la respuesta, que esta en el video largo.
tramos: segundos del video largo. musica: (acorde, segundo del short). calma: tramos del short sin bateria. marco: toma, [centro x, ancho visible, y en pantalla]."""
AV='HISTORIA COMPLETA EN EL CANAL'
MARCO=dict(pag1=[960,1660,900],dice=[1150,1180,900],abuelo0=[1290,960,960],listo=[960,1800,880],pasa=[960,1640,900],falta=[1100,1300,950],nota3=[960,1660,900])
SHORTS=dict(
 nombre=dict(tramos=[(.12,11.95),(116.05,121.15),(126.2,131.95)],gancho=['TIENE TU','NOMBRE'],gancho_t=1.0,adelanta=dict(cae=.75),marco=MARCO,aviso=dict(t=12.6,txt=AV),
  musica=[('Dm',0),('Am',5),('F',10),('Em',14),('Dm',17)],calma=[(17,30)]),
 voz=dict(tramos=[(162.8,190.75)],gancho=['TODOS TE','ESPERABAN'],gancho_t=1.1,marco=MARCO,aviso=dict(t=9.2,txt=AV),
  musica=[('F',0),('C',4),('F',8.8),('Em',12.4),('Dm',18.8),('Am',24.4)],calma=[(12.4,18.8)]),
 pan=dict(tramos=[(55.12,73.35),(195.9,197.5)],gancho=['EL JUEGO DE','TU ABUELO'],gancho_t=2.0,marco=MARCO,aviso=dict(t=7.9,txt=AV),
  musica=[('C',0),('Am',4.3),('F',7.8),('Em',11.6),('F',15.1),('Am',18.2)],calma=[(11.6,18.2)]))
