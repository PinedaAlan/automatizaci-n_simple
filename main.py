from funciones_agentes.obtener_clima import obtener_clima
from funciones_agentes.obtener_precio_accion import obtener_precio_accion
from utils.sanitizar import sanitizar

def main():
    print("\n" + "="*40)
    print("      *** Chatbot v1.0.0 ***")
    print(" Hola Gabriel, soy tu asistente virtual.")
    print("="*40)

    while True:
        entrada = input("\n---> ")
        user_input = sanitizar(entrada)

        if user_input in ["salir", "adios", "quit"]:
            print(">>> ¡Hasta luego!")
            break

        if "clima" in user_input or "temperatura" in user_input:
            # Extraemos solo el nombre de la ciudad quitando la palabra "clima"
            ciudad = user_input.replace("clima", "").replace("de", "").strip()
            print(">>> Consultando clima...")
            print(f">>> {obtener_clima(ciudad)}")
        
        elif "precio" in user_input or "accion" in user_input:
            # Extraemos el ticker/empresa
            empresa = user_input.replace("precio", "").replace("accion", "").replace("de", "").replace("la", "").strip()
            print(">>> Consultando bolsa...")
            print(f">>> {obtener_precio_accion(empresa)}")
        
        else:
            print(">>> No entiendo. Prueba con 'clima iztapalapa' o 'precio TSLA'.")

if __name__ == "__main__":
    main()