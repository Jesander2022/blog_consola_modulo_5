# Comprueba que un post tenga la estructura esperada.

from blog.datos import estados_post # esto llama a el modulo blog.datos

def validar_post(post):
    if not isinstance(post, dict):
        return False, "el post no es un diccionario"

    claves_obligatorias = ["id", "titulo", "contenido", "autor", "tags", "estado"]
    for clave in claves_obligatorias:
        if clave not in post:
            return False, f'falta la clave "{clave}"'

    if not isinstance(post.get("titulo"), str) or not post.get("titulo").strip():
        return False, "el título está vacío o no es texto"

    if not isinstance(post.get("contenido"), str) or not post.get("contenido").strip():
        return False, "el contenido está vacío o no es texto"

    autor = post.get("autor")
    if not isinstance(autor, dict):
        return False, "el autor no es un diccionario"

    if not autor.get("nombre"):
        return False, 'el autor no tiene la clave "nombre"'

    if not isinstance(post.get("tags"), list):
        return False, "los tags no son una lista"

    if post.get("estado") not in estados_post:
        return False, "el estado no es válido"

    return True, "válido"


# Valida cada publicación de la lista.
def validar_posts(lista):
    print("\nResultado de la validación:")

    for posicion, post in enumerate(lista, start=1):
        valido, mensaje = validar_post(post)
        id_post = post.get("id", posicion) if isinstance(post, dict) else posicion

        if valido:
            print(f"Post {id_post}: válido")
        else:
            print(f"Post {id_post}: error - {mensaje}")


