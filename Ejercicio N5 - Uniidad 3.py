#Ejercicio 5  — “Escape Room:"La Arena del Gladiador"

vida_gladiador = 100  
Vida_enemigo = 100
pociones_vida = 3   
danio_base = 15   #ataque gladiador
danio_base_enemigo = 12
turno_gladiador = True

gladiador = input("Escribe tu nombre de Gladiador: ")
while not gladiador.isalpha():
    print("Error: escribe tu nombre con letras.")
    gladiador = input("Escribe tu nombre de Gladiador: ")


print(f"Bienvenido: {gladiador}")

while vida_gladiador > 0 and Vida_enemigo > 0:
    if turno_gladiador:
        print("-" * 30)
        print(f"{gladiador}: {vida_gladiador}HP VS ENEMIGO: {Vida_enemigo}HP")
        print(f"Pociones de Vida: {pociones_vida}")
        print("-" * 30)
        print("1. ATAQUE PESADO")
        print("2. RAFAGA VELOZ")
        print("3. CURAR")
        opcion = input("Elige una opcion del 1 al 3: ")

        if not opcion.isdigit():
            print("Error: elija una opcion en formato numerico")
        else: opcion = int(opcion)
        if opcion < 1 or opcion > 3:
            print("Error: escriba una opcion del 1 al 3")

        elif opcion == 1:
            if Vida_enemigo < 20:
                ataque_final = danio_base * 1.5
                print(f"ATACASTE AL ENEMIGO POR {ataque_final} PUNTOS DE VIDA")
                Vida_enemigo -= ataque_final
            else: 
                Vida_enemigo -= 15
                print(f"ATACASTE AL ENEMIGO POR {danio_base} PUNTOS DE VIDA")

        elif opcion == 2:
            for atack in range(1, 4):
                print("Golpe Conectado por 5 de Daño")
                Vida_enemigo -= 5

        elif opcion == 3:
            if pociones_vida > 0:
                vida_gladiador += 30
                print("RECIBISTE 30 PUNTOS DE VIDA")
                if vida_gladiador > 100:
                    vida_gladiador = 100
                
                pociones_vida -= 1
            
            else: 
                print("No Quedan Pociones")
        turno_gladiador = False

    else:
        if Vida_enemigo > 0:
            print("¡El enemigo te atacó por 12 puntos de daño!")
            vida_gladiador -= 12

        turno_gladiador = True



print("="*30)
if vida_gladiador > 0:
    print(f"¡¡¡VICTORIA!!! {gladiador} ha ganado la Batalla")
else:
    print(f"DERROTA. has caido en combate")
print("="*30)