class Restaurante:
    nome = ""
    categoria = ""
    ativo = False

restaurante_praca = Restaurante()
restaurante_praca.nome = "Bistrô"
restaurante_praca.categoria = "Italiana"

nome_do_restaurante = restaurante_praca.nome

if restaurante_praca.ativo:
    print("O restaurante está ativo.")
else:
    print("O restaurante está inativo.")

categoria = Restaurante.categoria

restaurantes = [restaurante_praca]

print(f'Nome: {restaurante_praca.nome}, Categoria: {restaurante_praca.categoria}')