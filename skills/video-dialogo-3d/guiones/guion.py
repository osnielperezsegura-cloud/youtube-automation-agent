"""Motor de guiones de Elena y Jesus.
  python3 guion.py estructuras                         lista las estructuras
  python3 guion.py nuevo ESTRUCTURA SEGUNDOS SALIDA.json   plantilla con segundos y palabras por paso
  python3 guion.py revisar GUION.json                  comprueba las reglas de ../../guion.md
  python3 guion.py tabla GUION.json                    tabla para que el usuario apruebe
El mismo archivo aprobado es el guion.json que lee ../motor/voz.py."""
import json,os,re,sys
E=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'estructuras.json'))); RITMO=2.6   # palabras por segundo, pausas incluidas (medido con las voces del motor)
pal=lambda t:len([w for w in t.split() if re.search(r'\w',w)]); lista=lambda x:[] if not x else [x] if isinstance(x,str) else x
CIERRE=r'moraleja|recuerda (siempre|que)|en conclusi|en resumen|as[ií] que ya sabes|hasta (la pr[oó]xima|pronto)|continuar[aá]|fin\b|comparte|am[eé]n|nos vemos|gracias por ver'
VENTA=r'suscr[ií]b|s[ií]gue(me|nos)|dale (like|me gusta)|activa la campana|qu[eé]date hasta|escr[ií]be(lo|me)? (abajo|en los comentarios)|si no ves'
CULPA=r'dios te castig|te vas al infierno|por tu culpa dios|si no compart'
def tiempos(g):
    t=0; r=[]
    for l in g['lineas']: d=pal(l['texto'])/RITMO+l.get('silencio',0); r.append((t,t+d)); t+=d
    return r,t
def revisar(g):
    err,av=[],[]; L=g['lineas']; T,tot=tiempos(g); e=E.get(g.get('estructura'))
    if not e: return [f"Estructura desconocida: {g.get('estructura')}. Opciones: {', '.join(E)}"],[],tot
    ids=[p[0] for p in e['pasos']]; ps=[l.get('paso') for l in L]; falta=[i for i in ids if i not in ps]; Q=g.get('preguntas',{}); vac=[i+1 for i,l in enumerate(L) if not pal(l['texto']) or '...ESCRIBIR' in l['texto']]
    if vac: err.append(f'Lineas sin escribir: {vac}')
    if falta: err.append('Faltan pasos: '+', '.join(falta))
    if [ids.index(p) for p in ps if p in ids]!=sorted(ids.index(p) for p in ps if p in ids) or any(p not in ids for p in ps): err.append('Los pasos no siguen el orden de la estructura.')
    # cadena de preguntas
    ab=[]; vistas=set(); cen=g.get('pregunta_titulo'); mis=(g.get('misterio') or {}); fin=mis.get('pregunta'); mx=0
    for i,l in enumerate(L):
        n=i+1
        for q in lista(l.get('abre')):
            if q not in Q: err.append(f'Linea {n}: abre "{q}", que no esta en "preguntas".')
            if q in vistas: err.append(f'Linea {n}: "{q}" ya se habia abierto.')
            vistas.add(q); ab.append(q)
        mx=max(mx,len(ab))
        if len(ab)>3: err.append(f'Linea {n}: hay {len(ab)} preguntas abiertas ({", ".join(ab)}); el maximo es 3.')
        for q in lista(l.get('cierra')):
            if q not in ab: err.append(f'Linea {n}: cierra "{q}" sin haberla abierto.'); continue
            ab.remove(q)
            if not ab and l.get('paso') not in('climax','giro','respuesta'): err.append(f'Linea {n}: cierra "{q}" y no queda ninguna abierta. Abrir otra antes.')
    if not lista(L[0].get('abre')): err.append('La primera linea no abre ninguna pregunta.')
    if ab!=[fin]: err.append(f'Al final debe quedar abierto solo el misterio nuevo ({fin}); quedan: {", ".join(ab) or "ninguna"}.')
    if not str(mis.get('respuesta') or '').strip(): err.append('El misterio final no tiene respuesta decidida (y hay que anotarlo en skills/misterios.md).')
    ia=next((i for i,l in enumerate(L) if fin in lista(l.get('abre'))),None)
    if ia is not None and not 2<=tot-T[ia][0]<=12: av.append(f'El misterio nuevo ocupa {tot-T[ia][0]:.0f} s; lo normal son 2-10 s.')
    ic=next((i for i,l in enumerate(L) if cen in lista(l.get('cierra'))),None)
    if ic is None: err.append('Nadie responde la pregunta del titulo ("pregunta_titulo").')
    else:
        if ia is not None and ic>ia: err.append('La pregunta del titulo se responde despues del misterio final; debe ir antes.')
        if T[ic][0]/tot<.6: av.append(f'La pregunta del titulo se responde al {100*T[ic][0]/tot:.0f} %; conviene despues del 60 %.')
        io=next((i for i,l in enumerate(L) if cen in lista(l.get('abre'))),0)
        if T[io][0]/tot>.3: err.append('El conflicto del titulo aparece tarde; debe verse antes del 30 %.')
    # voces
    todo=[(i+1,l['texto'].lower()) for i,l in enumerate(L)]
    for n,t in todo:
        if re.search(VENTA,t): err.append(f'Linea {n}: pide suscribirse, comentar o quedarse en voz alta.')
        if re.search(CULPA,t): err.append(f'Linea {n}: usa miedo o culpa.')
    if re.search(CIERRE,todo[-1][1]): err.append('La ultima linea suena a despedida o moraleja.')
    cl=[l for l in L if l.get('paso') in('climax','giro','vuelta')]
    if not any(l['quien']=='jesus' and '?' in l['texto'] for l in cl): err.append('En el climax Jesus debe preguntar, no resolver.')
    if e is not None and 'climax' in ids and not any(l['quien']=='elena' for l in L if l.get('paso')=='climax'): err.append('En el climax Elena debe elegir con su propia voz.')
    j=sum(pal(l['texto']) for l in L if l['quien']=='jesus'); s=sum(pal(l['texto']) for l in L) or 1
    if j/s>.5: av.append(f'Jesus dice el {100*j/s:.0f} % de las palabras: suena a sermon. Mejor menos de la mitad.')
    for i,l in enumerate(L):
        if pal(l['texto'])>22: av.append(f'Linea {i+1}: {pal(l["texto"])} palabras; partirla o recortarla (maximo 22).')
    if pal(L[0]['texto'])/RITMO>7: av.append('La primera linea dura mas de 7 s.')
    # versiculo, pistas, cartel, titulo
    v=g.get('versiculo')
    if v:
        if not(v.get('cita') and v.get('texto') and v.get('version')): err.append('El versiculo necesita cita, texto y version.')
        if not v.get('comprobado'): err.append('El versiculo no esta marcado como comprobado.')
        if v.get('linea',0)>=len(L) or (ia is not None and v.get('linea',0)-1>=ia): err.append('El versiculo va antes del misterio final, nunca al cierre.')
    P=g.get('pistas',[])
    if not P: err.append('Falta al menos una pista que despues cambie de sentido.')
    for p in P:
        if not 1<=p['siembra']<p['paga']<=len(L): err.append(f'Pista "{p["que"]}": debe mostrarse antes de usarse.')
    c=g.get('cartel')
    if not c: av.append('Sin cartel de suscripcion.')
    else:
        x=T[c-1][0]/tot
        if not .3<=x<=.6: err.append(f'El cartel sale al {100*x:.0f} %; debe ir entre el 30 y el 60 %.')
        if L[c-1].get('paso') in('climax','respuesta','confesion','compania'): err.append('El cartel cae en un momento emotivo.')
    ti=g.get('titulo',''); mi=g.get('miniatura') or {}; op=g.get('titulos',[]); clave=lambda t:{w for w in re.findall(r'[a-záéíóúñü]{5,}',t.lower())}; tx=str(mi.get('texto',''))
    if len(op)<3 or ti not in op: err.append('Hacen falta 3 titulos en "titulos", con el elegido entre ellos.')
    # lo que no se puede contar antes de tiempo: el giro (escrito en "secreto") y el misterio
    sec=set(re.findall(r'\w+',' '.join(lista(g.get('secreto'))).lower())); err+= [] if sec else ['Falta "secreto": palabras del giro que titulo y miniatura no pueden decir.']
    for t in op+[tx,mi.get('idea','')]:
        q=sec&set(re.findall(r'\w+',t.lower()))
        if q: err.append(f'«{t[:60]}» descubre el giro ({", ".join(sorted(q))}).')
    for t in op:
        if '?' not in t: err.append(f'«{t}»: el titulo debe ser una pregunta, dilema o posibilidad.')
        if len(t)>70: av.append(f'«{t}»: {len(t)} letras; mejor 70 o menos.')
        if re.search(r'no vas a creer|incre[ií]ble|impactante|\b[A-ZÁÉÍÓÚÑ]{5,}\b.*\b[A-ZÁÉÍÓÚÑ]{5,}\b',t): av.append(f'«{t}»: suena a gancho exagerado.')
    if not 1<=len(tx.replace('|',' ').split())<=4: err.append('La miniatura lleva de 1 a 4 palabras.')
    if clave(tx)&clave(ti): err.append(f'Titulo y miniatura repiten: {", ".join(clave(tx)&clave(ti))}.')
    if not mi.get('idea') or not mi.get('contraste'): err.append('La miniatura necesita "idea" (un solo conflicto) y "contraste" (que se opone a que).')
    a,b=e['duracion']
    if not a*.85<=tot<=b*1.1: av.append(f'Dura unos {tot:.0f} s; esta estructura funciona entre {a} y {b} s.')
    ob=g.get('segundos')
    if ob and abs(tot-ob)>.15*ob: av.append(f'Dura unos {tot:.0f} s y se pidieron {ob}.')
    for i,p in enumerate(e['pasos']):
        k=[q for q,l in enumerate(L) if l.get('paso')==p[0]]
        if k and abs(100*T[k[0]][0]/tot-p[1])>14: av.append(f'"{p[0]}" empieza al {100*T[k[0]][0]/tot:.0f} % (guia: {p[1]} %).')
    return err,av,tot
def tabla(g):
    T,tot=tiempos(g); Q=g['preguntas']; N=dict(elena='Elena',jesus='Jesús'); f=lambda s:f'{int(s)//60}:{int(s)%60:02}'
    o=[f"# {g['titulo']}",'',f"**Estructura:** {E[g['estructura']]['nombre']} · **Duración:** unos {tot:.0f} s",'**Otros títulos:** '+' · '.join(t for t in g.get('titulos',[]) if t!=g['titulo']),f"**Miniatura:** «{g['miniatura'].get('texto','')}». {g['miniatura']['idea']} Contraste: {g['miniatura'].get('contraste','')}",'','| Seg. | Paso | Quién | Dice | En pantalla | Abre | Cierra |','|---|---|---|---|---|---|---|']
    for l,(a,_) in zip(g['lineas'],T): o.append(f"| {f(a)} | {l['paso'].replace('_',' ')} | {N.get(l['quien'],l['quien'].title())} | {l['texto']} | {l.get('pantalla','')} | {' '.join(Q[q] for q in lista(l.get('abre')))} | {' '.join(Q[q] for q in lista(l.get('cierra')))} |")
    o+=['',f"**Misterio para otro video:** {Q[g['misterio']['pregunta']]} Respuesta: {g['misterio']['respuesta']}"]
    if g.get('versiculo'): v=g['versiculo']; o.append(f"**Versículo (tarjeta):** «{v['texto']}» {v['cita']} ({v['version']})")
    return '\n'.join(o+['**Pistas:** '+'; '.join(f"{p['que']} (línea {p['siembra']} → {p['paga']})" for p in g['pistas'])])
if __name__=='__main__':
    a=sys.argv[1:] or ['estructuras']
    if a[0]=='estructuras':
        for k,e in E.items(): print(f"{k:9} {e['nombre']} ({e['duracion'][0]}-{e['duracion'][1]} s)\n          {e['usar']}\n          {' > '.join(p[0] for p in e['pasos'])}\n          Titulos: {' · '.join(e['titulos'])}\n          Miniatura: {e['miniatura']['idea']} Texto: {e['miniatura']['textos']}")
    elif a[0]=='nuevo':
        e,s=E[a[1]],float(a[2])
        if os.path.exists(a[3]): sys.exit('Ya existe: '+a[3])
        json.dump(dict(estructura=a[1],segundos=s,titulo='',titulos=[],secreto='',miniatura=dict(texto='',idea='',contraste=''),guia_titulos=e['titulos'],guia_miniatura=e['miniatura'],preguntas={},pregunta_titulo='',misterio=dict(pregunta='',respuesta=''),pistas=[],cartel=None,versiculo=None,motor='piper',pausa=.28,lineas=[dict(paso=p[0],quien='jesus' if p[4]=='jesus' else 'elena',texto='...ESCRIBIR',pantalla='',abre=[],cierra=[],guia=f"{p[3]} [{p[5] or 'sin pregunta nueva'}; {s*(p[2]-p[1])/100:.0f} s, unas {s*(p[2]-p[1])/100*RITMO:.0f} palabras; habla: {p[4]}]") for p in e['pasos']]),open(a[3],'w'),ensure_ascii=False,indent=1); print('creado',a[3])
    else:
        g=json.load(open(a[1]))
        if a[0]=='tabla': print(tabla(g))
        else:
            er,av,tot=revisar(g); print(f'Duracion estimada: {tot:.0f} s'); [print('ERROR ',x) for x in er]; [print('AVISO ',x) for x in av]; print('GUION CORRECTO' if not er else f'{len(er)} errores: corregir antes de ensenarlo'); sys.exit(bool(er))
