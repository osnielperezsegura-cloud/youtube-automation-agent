"""Ejemplo corto (vertical, unos 20 s): el sobre. Copiar esta carpeta para empezar una historia. ANCHO,ALTO=1920,1080 la hace horizontal."""
from base import crea
ANCHO,ALTO,BPM=1080,1920,104
# toma, linea del dialogo, palabra que la dispara (None: al empezar la linea; 'FIN': al acabar), numero de aparicion, transicion, calma
TOMAS=[('llega',0,None,1,'corte',0),('nombre',0,'y',1,'zoom',0),('abrir',1,None,1,'latigo',0),('cuenta',2,None,1,'giro',0),('nimoneda',2,'no',1,'glitch',0),
('pesa',3,None,1,'iris',1),('comparo',3,'el',1,'barras',1),('bien',4,None,1,'latigo',0),('abro',4,'lo',1,'zoom',0),('nota',5,'gracias',1,'latigoV',0),('quien',6,None,1,'barras',0),('nadie',7,None,1,'zoom',0),('todavia',7,'todavía',1,'glitch',0)]
GOLPES=[(0,'sobre',1,0),(0,'nombre',1,0),(2,'cuenta',1,0),(2,'moneda',1,0),(4,'abro',1,0),(5,'gracias',1,0),(7,'nadie',1,0),(7,'todavía',1,0)]
SUSCRIBE=(2,'cuenta',1); SUSCRIBE_OP=dict(txt='SÍGUEME',hecho='SIGUIENDO',y=None if ANCHO>ALTO else 1300)
sonido=crea(BPM=BPM,TENSO=('nadie','todavia'),EFECTOS=[(0,'sobre',1,'papel',.4),(2,'moneda',1,'moneda',.22),(3,'pesa',1,'pling',.16),(4,'abro',1,'papel',.5),(5,'gracias',1,'magia',.14),(7,'todavía',1,'silencio')])
