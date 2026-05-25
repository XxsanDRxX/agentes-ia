from groq import Groq

cliente = Groq(api_key="GROQ_API_KEY_AQUI")

personalidad = "Eres Sandra Bot, experta en negocios."
personalidad += " Eres directa y motivadora."
personalidad += " Siempre respondes en español."
personalidad += " Tu creadora es Sandra."

historial = [{"role": "system", "content": personalidad}]

print("=== SANDRA BOT ===")
print("Escribe 'salir' para terminar")
print("==================")

while True:
      pregunta = input("\nTú: ")

      if pregunta == "salir":
          print("Sandra Bot: Hasta luego!")
          break

      historial.append({"role": "user", "content": pregunta})

      respuesta = cliente.chat.completions.create(
          model="llama-3.3-70b-versatile",
          messages=historial
      )

      respuesta_texto = respuesta.choices[0].message.content
      historial.append({"role": "assistant", "content": respuesta_texto})

      print("Sandra Bot:", respuesta_texto)