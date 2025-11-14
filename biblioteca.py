#Sistema de  biblioteca 

biblioteca = []
historial = []

#  Definir ver libros

def ver_libro():
    if not biblioteca:
        print('No hay libros en la biblioteca')
        return
    
    print('\n===Libros disponibles===')
    for i, libro in enumerate(biblioteca, 1):
        estado = 'Disponible' if libro['disponible'] else 'prestado'
        print(f'{i}. {libro['titulo']} - {libro['autor']} ({estado})')
    print()

#   Agregar libros

def agregar_libros():

    print('\n===    Agrega un libro    ===')
    titulo = input('Cual es el nombre del libro: ')
    autor = input('Cual es el nombre del Auntor: ')

    libro = {
        'titulo': titulo,
        'autor': autor,
        'disponible': True
    }

    biblioteca.append(libro)
    print(f"El libro '{titulo}' fue agregado correctamente.\n")

# Prestamo de los libros 

def prestar_libro():
    if not biblioteca:
        return
    
    try:
        num = int(input('Cual es el número del libro: '))
        libro = biblioteca[num - 1]

        if libro['disponible']:
            libro['disponible'] = False
            historial.append(f"Prespado: '{libro['titulo']}'")
            print(f"Prestaste el libro: '{libro['titulo']}'\n")
        else:
            print('El libro ya esta prestado')
    except (ValueError, IndexError):
        print('Seleccion invalida')

# devolución de libros

def devolver_libro():
    ver_libro()

    if not biblioteca:
        return
    
    try:
        num = int(input('Número del libro a devolver: '))
        libro = biblioteca[num - 1]

        if not libro['disponible']:
            libro['disponible'] = True
            historial.append(f'Devuelto: {libro['titulo']}')
            print(f"Devolviste el libro: '{libro['titulo']}'\n")
        else:
            print("Ese libro no está prestado.\n")
    except (ValueError, IndexError):
        print('Seleccion invalida')

# historial del prestamo

def historia_de_prestamo():

    print('\n===    Histarial de prestamo    ===')

    if not historial:
        print('No has realizado prestamos')
        return

    for resgistro in historial:
        print(resgistro)

    print()

#     Menú principal 

def menu():

    while True:
        print("========= BIBLIOTECA VIRTUAL =========")
        print("1. Ver libros")
        print("2. Agregar libro")
        print("3. Prestar libro")
        print("4. Devolver libro")
        print("5. Ver historial")
        print("6. Salir")

        opcion = int(input('Ingrese la opcion que deseas: '))

        if opcion == 1:
            ver_libro()
        elif opcion == 2:
            agregar_libros()
        elif opcion == 3:
            prestar_libro()
        elif opcion == 4:
            devolver_libro()
        elif opcion == 5: 
            historia_de_prestamo()
        elif opcion == 6:
            print('Saliste del programa')
            break
        else:
            print('Opcion invaliad')

menu()
