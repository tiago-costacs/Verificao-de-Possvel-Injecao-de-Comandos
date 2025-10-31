def verificar_comando(comando):
    caracteres_suspeitos = [';', '&', '|', '$']

    for c in caracteres_suspeitos:
        if c in comando:
            return "Comando Suspeito"
    
    return "Comando Seguro"

comando_usuario = input()
print(verificar_comando(comando_usuario))
