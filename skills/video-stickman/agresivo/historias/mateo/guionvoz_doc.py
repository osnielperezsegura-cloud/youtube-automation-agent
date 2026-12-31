from guionvoz import D,pro
from docx import Document
from docx.shared import Pt,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
P=[("Los tres platos","Misterio","«O nunca», firme y bajo","Muy cerca del micrófono, espiando por una ventana."),
("Quién es Mateo","Ternura, luego culpa","«Te fuiste tú»","Cálido con los domingos. En «Te fuiste tú» se apaga la sonrisa."),
("El repuesto","Alegría que se rompe","«Tú solo eras el repuesto»","Sonríe con las gallinas. Desde «la valla», los celos duelen; termina con rabia."),
("El refresco","Rabia y desconcierto","«Habrías preferido un puñetazo»","Rápido al romper la bici. Frena en seco ante el refresco: le duele que sean buenos con él."),
("El cuaderno","Miedo","«No vuelvas», casi sin voz","Lento. Tiene miedo de una página que no se atreve a abrir."),
("Ramona","Humor en susurros","«Ramona, no... Ramona, sí»","El momento gracioso. Susurra como quien no quiere despertar a nadie; remata resignado."),
("El tercer plato","Silencio, emoción","«Mateo», voz quebrada","Sin aire, escondido. Deja una pausa larga antes del nombre."),
("La puerta","Nervios y sorpresa","«¡Tú eres el del cuaderno!»","Tom habla alegre y rápido. Las dos últimas frases son una tentación, muy bajas."),
("«Eras tú»","Vergüenza","«Eras tú», sin gritar","Tom no grita: le duele. Casi todo son silencios."),
("El charco","Rabia y urgencia","«La tinta se está borrando»","Empieza enfadado y frío. Desde «El agua», acelera hasta quedarse sin aire."),
("La última página","Amor del abuelo","«Nunca fue el repuesto»","Habla el abuelo: grave, lento, cansado y cariñoso. Es el corazón de la historia."),
("El timbre","Esperanza","«Y corre»","Empieza en un susurro y crece. No hay prisa: cada toque del timbre pesa."),
("El abrazo","Llanto contenido","«No te deja terminar»","Muy corto. La disculpa se corta a la mitad de verdad."),
("La mesa","Calma, humor suave","«Dios tampoco quitó nunca mi plato de la mesa»","Baja la tensión. La frase del abuelo, sencilla y sin tono de sermón."),
("El cuarto plato","Suspenso","«Ese es mi padre»","Risa de Tom que se congela. La última frase termina en seco, sin tono de cierre.")]
PROMPT="""Eres un narrador profesional de historias, hombre joven, con acento latino neutro. Le cuentas a un amigo, de cerca y en voz baja, algo que le está pasando a él ahora mismo. No lees: lo estás viviendo con él.

INTERPRETACIÓN
- Cambia de emoción con cada frase. Nunca mantengas el mismo tono más de dos frases seguidas.
- Empieza con misterio, como quien espía por una ventana bajo la lluvia.
- En los recuerdos felices, sonríe al hablar: se tiene que notar en la voz.
- En los momentos tristes, baja el volumen y habla más lento. La voz se quiebra un instante y sigue; no exageres el llanto.
- Con la gallina Ramona, susurra con humor.
- Cuando corre, acelera y habla con poco aire.
- El final no es una despedida: sube la tensión y corta en seco en «la puerta».

PAUSAS
- Los puntos suspensivos son silencios de medio segundo a un segundo. Respétalos.
- Haz una pausa corta antes de cada palabra importante.
- Deja oír alguna respiración natural antes de las frases emotivas.

PERSONAJES
- El abuelo (lo que escribe): voz más grave, lenta, cálida y un poco cansada.
- Tom: voz más joven y viva; cuando reconoce a Mateo, baja y dolida, sin gritar.
- Mateo: voz insegura, con vergüenza.
- No imites voces de forma cómica. Solo cambia peso, ritmo y volumen.

REGLAS
- Di el texto exacto: no añadas, quites ni cambies ninguna palabra.
- No leas las palabras entre corchetes.
- Nada de tono de anuncio, locutor de radio ni voz de tráiler.
- Pronuncia claro los nombres: Mateo, Tom, Ramona.
- Sin música, sin efectos y sin eco."""
d=Document(); st=d.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11.5); T=[]
def H(t,n=1): d.add_heading(t,n); T.append('\n'+t+'\n')
def p(t,style=None,mark=''): d.add_paragraph(t,style=style); T.append(mark+t)
def caja(t):
    q=d.add_table(1,1); q.style='Table Grid'; c=q.cell(0,0); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:fill'),'FFF4DC'); c._tc.get_or_add_tcPr().append(s)
    L=t.split('\n'); c.paragraphs[0].add_run(L[0])
    for l in L[1:]: c.add_paragraph(l)
    d.add_paragraph(); T.append('\n'+t+'\n')
def tabla(R):
    q=d.add_table(0,len(R[0])); q.style='Light Grid Accent 1'
    for r in R:
        for c,v in zip(q.add_row().cells,r): c.text=v
        T.append('| '+' | '.join(r)+' |')
    d.add_paragraph()
d.add_heading('Mateo: voz para el narrador',0); T.append('Mateo: voz para el narrador')
p('Video: «¿Volverías a casa después de 5 años?»')
H('Cómo usarlo'); p('Genera 15 audios, uno por bloque, con la misma voz y los mismos ajustes que en «El cuaderno».')
for i,x in enumerate(["Elige la voz Francisco – Friendly, Clean, Natural (ElevenLabs, ID EK54is7sa3aPFLD9BwCC).","Si hay un campo de estilo o instrucciones, pega ahí el prompt del narrador.","Pega el bloque 1 en el campo de texto y genera. Las palabras entre corchetes son órdenes de actuación: no deben oírse.","Si suena bien, sigue con los demás sin cambiar nada.","Nombra cada audio con su número: 1.wav, 2.wav… hasta 15.wav. Haz un ZIP y súbelo al chat."],1): d.add_paragraph(x,style='List Number'); T.append(f'{i}. {x}')
tabla([("Ajuste","Valor"),("Modelo","ElevenLabs v3 o v4, los que entienden corchetes"),("Idioma","Español latino"),("Estabilidad","Natural; si suena plano, Creativo"),("Velocidad","1.0 (normal)"),("Duración total esperada","DUR"),("Formato","WAV o MP3, sin música ni efectos")])
H('Prompt del narrador'); p('Pégalo en el campo de estilo o instrucciones.'); caja(PROMPT)
H('Guion con emociones'); p('Copia cada recuadro completo, con sus corchetes. Las etiquetas van en inglés porque así las entiende mejor la herramienta; la voz habla en español.')
for i,(a,b) in enumerate(zip(P,D),1): H(f'Bloque {i}: {a[0]}',2); p(a[3]); caja(pro(b))
H('Qué escuchar en cada audio'); tabla([("Bloque","Emoción","Frase clave")]+[(str(i),a[1],a[2]) for i,a in enumerate(P,1)])
H('Si lee los corchetes en voz alta'); p('Cambia al modelo v3 o v4. Si no puedes, borra los corchetes y escribe en el campo de estilo la emoción de la tabla de arriba.')
H('Antes de subirlo')
for x in ["Se oye la misma voz en los 15 audios.","No se leyó ningún corchete.","No falta, sobra ni cambia ninguna palabra: el video se sincroniza palabra por palabra.","«Fue culpa mía» y «Mateo» emocionan sin sonar exagerados.","El bloque 15 termina en seco, sin tono de despedida."]: d.add_paragraph('☐ '+x); T.append('- [ ] '+x)
import sys; dur=sys.argv[1]
for q in d.tables:
    for c in q._cells:
        if c.text=='DUR': c.text=dur
d.save('../Mateo - voz del narrador.docx'); open('../Mateo - voz del narrador.txt','w',encoding='utf-8-sig').write('\n'.join(T).replace('DUR',dur))
L=[pro(x) for x in D]; print('bloques',len(L),'mas largo',max(map(len,L)),'total caracteres',sum(map(len,L)))
