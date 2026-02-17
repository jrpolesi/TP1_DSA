# Imagine que você tem um tabuleiro de xadrez e coloca um único grão de arroz em um quadrado. No segundo quadrado, você coloca 2 grãos de arroz, já que isso é o dobro da quantidade de arroz no quadrado anterior. No terceiro quadrado, você coloca 4 grãos. No quarto quadrado, você coloca 8 grãos, e no quinto quadrado, você coloca 16 grãos, e assim por diante.

# Escreva a função em python que calcula em qual quadrado do tabuleiro você precisará colocar uma determinada quantidade de grãos de arroz. Por exemplo, para 16 grãos, a função retornará 5, já que você colocará os 16 grãos no quinto quadrado.

def find_square(grains):
  square = 1
  current_grains = 1

  while current_grains < grains:
    current_grains *= 2
    square += 1

  if current_grains != grains:
    return 0

  return square

print(find_square(16))
