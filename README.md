# Blog por consola

Proyecto realizado en Python para administrar publicaciones de un blog desde la terminal.

## Funcionalidades

El programa permite:

1. Ver todos los posts.
2. Buscar posts por título.
3. Filtrar posts por tag.
4. Validar la estructura de los posts.
5. Salir del programa.

## Cómo ejecutar el programa

1. Abrir una terminal.
2. Entrar a la carpeta del proyecto.
3. Ejecutar:

```bash
python main.py
```

## Estructura del proyecto

```text
blog_consola_modulo_5/
├── main.py
├── README.md
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── operaciones.py
    └── validaciones.py
```

## Descripción de los archivos

- `main.py`: inicia y controla el flujo del programa.
- `blog/datos.py`: contiene el autor, los posts, tags y estados.
- `blog/menu.py`: muestra el menú y recibe la opción del usuario.
- `blog/operaciones.py`: permite listar, buscar y filtrar posts.
- `blog/validaciones.py`: comprueba que los posts tengan datos válidos.

## Autor

Jesander