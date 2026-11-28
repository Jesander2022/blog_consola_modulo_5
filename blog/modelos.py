class Autor:
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(
            datos.get("nombre", ""),
            datos.get("bio", ""),
            datos.get("especialidad", ""),
            datos.get("redes_sociales", [])
        )
class Post:
    def __init__(self, id_post, titulo, contenido, autor, tags, estado):
        self.id = id_post
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado
        }
    @classmethod
    def desde_diccionario(cls, datos):
        autor = Autor.desde_diccionario(datos.get("autor", {}))

        return cls(
            datos.get("id", 0),
            datos.get("titulo", ""),
            datos.get("contenido", ""),
            autor,
            datos.get("tags", []),
            datos.get("estado", "borrador")
        )
        

class Blog:
    def __init__(self, posts=None):
        if posts is None:
            self.posts = []
        else:
            self.posts = posts

    def agregar_post(self, post):
        self.posts.append(post)

    def listar_posts(self, lista=None):
        if lista is None:
            lista = self.posts

        if not lista:
            print("No hay posts para mostrar.")
            return

        print("\nPosts disponibles:")
        for post in lista:
            print(
                f"- {post.titulo} | "
                f"Autor: {post.autor.nombre} | "
                f"Estado: {post.estado}"
            )

    def buscar_por_titulo(self, termino):
        resultados = []

        for post in self.posts:
            if termino.lower() in post.titulo.lower():
                resultados.append(post)

        return resultados

    def filtrar_por_tag(self, tag_buscado):
        resultados = []

        for post in self.posts:
            for tag in post.tags:
                if tag_buscado.lower() == tag.lower():
                    resultados.append(post)
                    break

            return resultados
    def a_lista_diccionarios(self):
      lista_posts = []

      for post in self.posts:
       lista_posts.append(post.a_diccionario())

       return lista_posts    

    def siguiente_id(self):
     if not self.posts:
            return 1

     return max(post.id for post in self.posts) + 1