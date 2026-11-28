#perfil_autor = {
########    "nombre": "Jesander",
 #   "bio": "Estudiante de programación",
#    "especialidad": "Python",
 #   "redes_sociales": ["@jesander", "@jesander_dev"]
#}

# Estados y etiquetas disponibles
#estados_post = ("borrador", "publicado", "archivado")
#etiquetas_blog = {"Python", "Web", "Django", "Python"}

# Lista de publicaciones del blog
#posts = [
 #   {
#        "id": 1,
 #       "titulo": "Aprendiendo Python",
 #       "contenido": "Mis primeros pasos creando programas con Python.",
#        "autor": perfil_autor,
 #       "tags": ["Python", "Principiantes"],
#        "estado": "publicado"
#    },
#    {
#        "id": 2,
 #       "titulo": "Introducción a Django",
#        "contenido": "Django es un framework para crear aplicaciones web.",
#  3      "autor": perfil_autor,
 #    "tags": ["Django", "Web", "Python"],
  #      "estado": "borrador"
   # },
    #{
     #   "id": 3,
      # "titulo": "Listas en Python",
       # # Este post no tiene contenido para probar la validación.
        #"autor": perfil_autor,
        #"tags": ["Python", "Listas"],
        #"estado": "archivado"
 #   #}
#]###############################################desde aqui se reemplaza po json

# Permite trabajar con archivos JSON.
import json

# Permite encontrar la ruta de posts.json de forma segura.
from pathlib import Path

# Importamos Post para convertir los diccionarios de JSON en objetos Post.
from blog.modelos import Post


# Estados que puede tener un post.
estados_post = ("borrador", "publicado", "archivado")

# Esta es la ubicación del archivo posts.json.
RUTA_POSTS = Path(__file__).resolve().parent.parent / "posts.json"


# Carga los datos de posts.json y los convierte en objetos Post.
def cargar_posts():
    try:
        # Abrimos el archivo JSON en modo lectura.
        with open(RUTA_POSTS, "r", encoding="utf-8") as archivo:
            datos_json = json.load(archivo)

    # Si el archivo no existe, devolvemos una lista vacía.
    except FileNotFoundError:
        print("No existe posts.json. Se iniciará el blog sin posts.")
        return []

    # Si el archivo está vacío o tiene JSON incorrecto, evitamos que el programa se cierre.
    except json.JSONDecodeError:
        print("posts.json tiene datos inválidos. Se iniciará el blog sin posts.")
        return []

    # Comprobamos que JSON contenga una lista.
    if not isinstance(datos_json, list):
        print("posts.json debe contener una lista de posts.")
        return []

    # Aquí guardaremos los objetos Post creados.
    posts = []

    # Recorremos los diccionarios que vinieron desde JSON.
    for datos_post in datos_json:
        try:
            # Convertimos cada diccionario en un objeto Post.
            post = Post.desde_diccionario(datos_post)
            posts.append(post)

        except (AttributeError, TypeError):
            print("Se ignoró un post con datos inválidos.")

    return posts


# Guarda los objetos Post del Blog dentro de posts.json.
def guardar_posts(blog):
    try:
        # Convertimos todos los objetos Post a diccionarios.
        datos_posts = blog.a_lista_diccionarios()

        # Abrimos el archivo en modo escritura y guardamos los datos.
        with open(RUTA_POSTS, "w", encoding="utf-8") as archivo:
            json.dump(datos_posts, archivo, ensure_ascii=False, indent=4)

        print("Posts guardados correctamente en posts.json.")

    except (OSError, TypeError):
        print("No se pudieron guardar los posts en JSON.")