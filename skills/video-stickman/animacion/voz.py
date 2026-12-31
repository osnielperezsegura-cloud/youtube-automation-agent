"""Voz en espanol con tiempos por palabra. Uso (dentro de la carpeta de trabajo): python3 voz.py"""
import os, asyncio, json, certifi
if os.environ.get("SSL_CERT_FILE"): certifi.where=lambda:os.environ["SSL_CERT_FILE"]   # proxy con certificado propio
import edge_tts
os.makedirs("voz",exist_ok=True)
B=["Pisas un charco. El agua entra por el agujero de tu zapato. Y ahí, flotando, hay un billete de veinte dólares.",
"Te llamas Tom, tienes veinte años y es todo el dinero que tienes. Alcanza para una sola cosa.",
"Levantas la vista. En la vitrina, las zapatillas rojas que llevas meses mirando. Oferta: veinte dólares. Solo hoy, hasta las seis.",
"Corres hacia la puerta. Pero en la acera hay un anciano descalzo. Busca algo en el suelo. Su cartel dice: «Por favor, una ayuda».",
"«Alguien más lo ayudará», piensas. Das un paso. Tu zapato hace: chof. Das otro. Chof. Hasta tu zapato te está juzgando.",
"Te sientas a su lado. Se llama Julio. Hoy su hija cumple años, y el último autobús sale a las seis. «Tenía el pasaje», te dice. «Lo perdí esta mañana».",
"Miras el billete. En una esquina hay una estrella dibujada a mano. Miras su cartel. La misma estrella.",
"Cinco y cincuenta y ocho. El vendedor empieza a bajar la persiana. El autobús enciende el motor.",
"Aprietas el billete. Miras las zapatillas. Miras a Julio. Y abres la mano. «Creo que esto es suyo». La persiana se cierra. Julio sube.",
"Empieza a llover. Pisas el mismo charco. El agua entra por el mismo agujero. Pero en la ventana del autobús, Julio dibuja una estrella. Y esta vez, sonríes."]
async def one(i,t):
    c=edge_tts.Communicate(t,"es-MX-JorgeNeural",rate="-4%",boundary="WordBoundary"); w=[]
    with open(f"voz/{i}.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            else: w.append([ch["offset"]/1e7,ch["duration"]/1e7,ch["text"]])
    return w
async def main():
    r=await asyncio.gather(*[one(i,t) for i,t in enumerate(B)])
    json.dump({"textos":B,"palabras":r},open("voz.json","w"),ensure_ascii=False)
asyncio.run(main())
