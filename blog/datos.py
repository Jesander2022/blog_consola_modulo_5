perfil_autor = {
    "nombre": "Jesander",
    "bio": "Estudiante de programación",
    "especialidad": "Python",
    "redes_sociales": ["@jesander", "@jesander_dev"]
}

# Estados y etiquetas disponibles
estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Python", "Web", "Django", "Python"}

# Lista de publicaciones del blog
posts = [
    {
        "id": 1,
        "titulo": "Aprendiendo Python",
        "contenido": "Mis primeros pasos creando programas con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Introducción a Django",
        "contenido": "Django es un framework para crear aplicaciones web.",
        "autor": perfil_autor,
        "tags": ["Django", "Web", "Python"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Listas en Python",
        # Este post no tiene contenido para probar la validación.
        "autor": perfil_autor,
        "tags": ["Python", "Listas"],
        "estado": "archivado"
    }
]