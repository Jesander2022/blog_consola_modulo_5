# Blog por consola con POO y JSON

Proyecto realizado en Python para administrar publicaciones de un blog desde la terminal.

En esta versión, el programa usa Programación Orientada a Objetos y guarda los posts en un archivo JSON.

## Funcionalidades

El programa permite:

1. Ver todos los posts.
2. Buscar posts por título.
3. Filtrar posts por tag.
4. Crear un nuevo post.
5. Validar posts.
6. Guardar posts en JSON.
7. Salir del programa.

## Cómo ejecutar el programa

1. Abrir una terminal.
2. Entrar a la carpeta del proyecto.
3. Ejecutar:

```bash
python main.py
```

## Clases principales

- `Autor`: representa la información de una persona autora.
- `Post`: representa una publicación del blog.
- `Blog`: guarda y administra una lista de objetos `Post`.

## Persistencia JSON

Los posts se cargan desde el archivo `posts.json` al iniciar el programa.

Cuando se elige la opción de guardar, los objetos se convierten en diccionarios y se guardan nuevamente en `posts.json`.

Esto permite que los posts creados no se pierdan al cerrar el programa.

## Estructura del proyecto

```text
blog_consola_modulo_5/
├── main.py
├── README.md
├── posts.json
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── modelos.py
    ├── operaciones.py
    └── validaciones.py
```

## Descripción de los archivos

- `main.py`: inicia y controla el programa.
- `blog/modelos.py`: contiene las clases `Autor`, `Post` y `Blog`.
- `blog/datos.py`: carga y guarda posts en `posts.json`.
- `blog/menu.py`: muestra las opciones del menú.
- `blog/validaciones.py`: valida los datos de los posts.
- `posts.json`: almacena los datos de los posts.

## Autor

Jesander