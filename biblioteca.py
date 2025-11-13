#Sistema de  biblioteca 

biblioteca = []
historia = []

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
    if not biblioteca():
        return
    
    try:
        num = int(input('Cual es el número del libro: '))
        libro = biblioteca[num - 1]

        if libro['disponible']:
            libro['disponible'] = False
            historia.append(f"Prespado: '{libro['titulo']}'")
            print(f"Prestaste el libro: '{libro['titulo']}'\n")
        else:
            print('El libro ya esta prestado')
    except (ValueError, IndexError):
        print('Seleccion invalida')



