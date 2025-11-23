def menu():
    print("\n MENU PLAYLIST")
    print("1. Registrar canción")
    print("2. Reportar lista de canciones")
    print("3. Reportar duración total de la playlist")
    print("4. Reportar canción más popular")
    print("5. Reportar canción menos popular")
    print("6. Buscar canción")
    print("7. Top 5 canciones más populares")
    print("8. Salir")

def main():
    playlists =[]
    artistas = []
    duraciones = []
    popularidades = []

    while True:
        menu()
        opcion = int(input  ("Seleccione una opción: "))

        if opcion == 1:
            cancion = input("Ingresa el nombre de la canción a registrar: ").title()
            artista = input("Ingresa el nombre del artista: ").title()
            duracion = input("Ingresa la duración de la canción (mm:ss): ")
            popularidad = int(input("Ingresa la popularidad de la canción (1-100): "))
            artistas.append(artista)
            duraciones.append(duracion)
            popularidades.append(popularidad)
            if cancion in playlists:
                print(f'La canción "{cancion}" ya está registrada.')
            else:
                playlists.append(cancion)
                print(f'La canción "{cancion}" ha sido registrada.')

        elif opcion == 2:
            if playlists:
                print("Lista de canciones:")
                for i in range (len(playlists)):
                    print(f"{i + 1}. {playlists[i]}")
            else:
                print("No hay canciones registradas.")

        elif opcion == 3:
            suma = suma(duraciones)
            print("Duración total de la playlist:({suma})")
            
        elif opcion == 4:
            max = 0
            cancion_popular
            for i in range(len(playlists)):
                if(popularidades > max):
                   max = popularidades[i]
                   cancion_popular = playlists[i]
            print(f"Canción más popular: {cancion_popular}")

        elif opcion == 5:
            min = 100
            cancion_popular
            for i in range(len(playlists)):
                if(popularidades < max):
                   min = popularidades[i]
                   cancion_popular = playlists[i]
            print(f"Canción menos popular: {cancion_popular}")

        elif opcion == 6:
            cancion = input("Ingresa el nombre de la canción a buscar: ").title()
            encontrado = False
            for i in range(len(playlists)):
                if cancion == playlists[i]:
                    encontrado = True
                    print(f"La canción {cancion} se encuentra en la posición {i + 1} de la lista.")
                    break
            if not encontrado:
                print(f'La canción "{cancion}" no se encuentra en la lista.')

        elif opcion == 7:
            min_pop =int(input("popularidad mínima para el top 5: "))
            max_pop =int(input("popularidad máxima para el top 5: "))
            print(f"Top 5 canciones más populares entre {min_pop} y {max_pop}:")
            for i in range (1,6):
                print(f"{i}. Canción Popular {i} (Popularidad: {min_pop + i * (max_pop - min_pop) // 6})")

        elif opcion == 8:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")
    
main()