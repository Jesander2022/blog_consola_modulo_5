
# Recorre y muestra los datos principales de cada post.
def listar_posts(lista):
    if not lista:
        print("No hay posts para mostrar.")
        return

    print("\nPosts disponibles:")
    for post in lista:
        titulo = post.get("titulo", "Sin título")
        autor = post.get("autor", {})
        estado = post.get("estado", "Sin estado")

        if isinstance(autor, dict):
            nombre_autor = autor.get("nombre", "Autor sin nombre")
        else:
            nombre_autor = "Autor inválido"

        print(f"- {titulo} | Autor: {nombre_autor} | Estado: {estado}")


# Busca posts cuyo título contenga el término ingresado.
def buscar_por_titulo(lista, termino):
    resultados = []

    for post in lista:
        titulo = post.get("titulo", "")
        if isinstance(titulo, str) and termino.lower() in titulo.lower():
            resultados.append(post)

    return resultados


# Filtra los posts que tienen el tag indicado.
def filtrar_por_tag(lista, tag_buscado):
    resultados = []

    for post in lista:
        tags = post.get("tags", [])

        if isinstance(tags, list):
            for tag in tags:
                if isinstance(tag, str) and tag_buscado.lower() == tag.lower():
                    resultados.append(post)
                    break

    return resultados