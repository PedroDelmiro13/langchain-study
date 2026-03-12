from langserve import RemoteRunnable

chain_remota = RemoteRunnable("http://localhost:8000/tradutor")
texto = chain_remota.invoke({"idioma": "espanhol", "texto": "Jã comeu hoje? se não, vá comer!"})
print(texto)