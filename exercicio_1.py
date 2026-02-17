# Escreva um código usando list comprehension em Python que retorne os caracteres individua››is de uma string que não são caracteres de espaço em branco. Aplique-a à string "Sítio do pica-pau amarelo \n 2023”.

def remove_whitespace(string):
    return [char for char in string if char not in " \t\n\r"]


print(remove_whitespace("Sítio do pica-pau amarelo \n 2023"))
