import requests
import urllib.parse


API_KEY = "17739df0-e5fa-423f-9a03-8974d5381e1b"

# Diccionario de medios de transporte disponibles en la API de GraphHopper
MEDIOS_TRANSPORTE = {
    "1": ("car", "🚗 Automóvil"),
    "2": ("bike", "🚴 Bicicleta"),
    "3": ("foot", "🚶 A pie")
}


def obtener_coordenadas(ciudad):
    """Obtiene latitud y longitud de una ciudad usando la API de Geocoding."""
    url = f"https://graphhopper.com/api/1/geocode?q={urllib.parse.quote(ciudad)}&locale=es&key={API_KEY}"
    response = requests.get(url).json()
    if response.get("hits"):
        point = response["hits"][0]["point"]
        return point["lat"], point["lng"]
    return None, None


def elegir_medio_transporte():
    """Solicita al usuario que elija el medio de transporte para el viaje."""
    print("\n🚦 Seleccione el medio de transporte:")
    for clave, (codigo, nombre) in MEDIOS_TRANSPORTE.items():
        print(f"  {clave}. {nombre}")

    while True:
        opcion = input("Ingrese el número de opción: ").strip()
        if opcion in MEDIOS_TRANSPORTE:
            return MEDIOS_TRANSPORTE[opcion][0]
        print("❌ Opción inválida, intente nuevamente.")


def calcular_viaje(origen, destino, vehiculo):
    """Calcula la ruta, distancia (km y millas), tiempo y narrativa del viaje."""
    lat1, lon1 = obtener_coordenadas(origen)
    lat2, lon2 = obtener_coordenadas(destino)

    if lat1 is None or lat2 is None:
        print(f"❌ Error: No se pudieron encontrar las coordenadas para {origen} o {destino}.")
        return

    url = f"https://graphhopper.com/api/1/route?point={lat1},{lon1}&point={lat2},{lon2}&vehicle={vehiculo}&locale=es&key={API_KEY}&instructions=true"
    res = requests.get(url).json()

    if "paths" in res:
        path = res["paths"][0]
        # Distancia de metros a kilómetros y a millas
        distancia_km = path["distance"] / 1000
        distancia_millas = distancia_km * 0.621371
        tiempo_ms = path["time"]

        # Conversión de milisegundos a Horas, Minutos y Segundos
        segundos_totales = int(tiempo_ms / 1000)
        horas = segundos_totales // 3600
        minutos = (segundos_totales % 3600) // 60
        segundos = segundos_totales % 60

        # Despliegue de resultados con 2 decimales
        print("\n" + "="*50)
        print(f"🌎 NARRATIVA DEL VIAJE: {origen.upper()} (Chile) ➜ {destino.upper()} (Argentina)")
        print("="*50)
        print(f"📍 Distancia total: {distancia_km:.2f} km / {distancia_millas:.2f} millas")
        print(f"⏱️ Duración del viaje: {horas} horas, {minutos} minutos y {segundos} segundos")
        print(f"🚦 Medio de transporte: {vehiculo}")
        print("-"*50)

        print("🗺️ Indicaciones de la ruta:")
        for idx, inst in enumerate(path.get("instructions", []), 1):
            print(f" {idx}. {inst['text']} ({inst['distance']/1000:.2f} km)")
        print("="*50)
    else:
        print("❌ No se pudo calcular la ruta entre las ciudades proporcionadas.")


# Bucle principal del programa
while True:
    print("\n--- 🌎 Viaje entre Chile y Argentina - Consumo de API GraphHopper ---")
    origen = input("Ciudad de Origen (Chile) (o presione 's' para salir): ")
    if origen.lower() == 's':
        print("Saliendo del programa...")
        break

    destino = input("Ciudad de Destino (Argentina) (o presione 's' para salir): ")
    if destino.lower() == 's':
        print("Saliendo del programa...")
        break

    vehiculo = elegir_medio_transporte()
    calcular_viaje(origen, destino, vehiculo)