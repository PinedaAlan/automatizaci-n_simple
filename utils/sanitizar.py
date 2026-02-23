import unicodedata

def sanitizar(text):
    # Convertir a minúsculas y eliminar espacios extra
    text = text.lower().strip()
    # Eliminar tildes, ñ, diéresis y otros caracteres especiales
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    # Reemplazar la ñ que fue normalizada de forma manual si es necesario
    return text