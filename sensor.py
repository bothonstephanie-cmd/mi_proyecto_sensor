def leer_sensor():
    temperatura = 22.5
    humedad = 60 
    print(f"Temperatura: {temperatura}C - Humedad: {humedad}%")
    if temperatura > 30:
        print("Alerta: Temperatura elevada")

leer_sensor()
