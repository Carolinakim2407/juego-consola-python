

from clases.enemigo import Enemigo
from clases.jugador import Jugador
import random

def main():

    nombre_jugador = input('Bienvenido a la aventura en el espacio. Porfavor ingrese tu nombre: ')
    jugador= Jugador(nombre_jugador)

    enemigos = [Enemigo('alien',50,10), Enemigo('robot',30,5), Enemigo('mostruo', 70,15)]
    enemigos_derrotados = []
    print('Comienza el juego')

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue
        print(f'Te encuentras con {enemigo_actual.nombre} en tu camino')

        while enemigo_actual.salud > 0 : 
            accion = input('Qué deseas hacer? (atacar/huir): ').lower()

            if accion == 'atacar':
                dano_jugador = jugador.atacar()
                print(f'Has atacado al {enemigo_actual.nombre} y le has causado {dano_jugador} de daño')
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(f' el {enemigo_actual.nombre} te atacó y te causó {dano_enemigo} de daño')
                    jugador.recibir_dano(dano_enemigo)
            elif accion == 'huir':
                print('Has decidido huir del combate')
                break 

        if jugador.salud <= 0: 
            print('Has perdido la partida')
            break

        if enemigo_actual.salud <=0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)    

        continuar = input('Quieres seguir explotando?(s/n) : ').lower()
        if continuar != 's':
            print('Gracias por haber jugado batallas galácticas')
            break
    if not enemigos:
        print("felicidades has derrotado a todos los enemigos")

if __name__ == '__main__':
    main()

