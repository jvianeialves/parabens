#Instituto deComputaça
print ("helo wolrd!")
nome1 = input ('Informe o nome do aluno 1: ')
nome2 = input ('Informe o nome do aluno 2: ')
nome3 = input ('Informe o nome do aluno 3: ')
notal =float (input (f'Informe a nota de (nome1): '))
nota2 =float (input (f'Informe a nota de (nome2): '))
nota3 =float (input (f'Informe a nota de (nome3): '))

media =(notal + nota2 + nota3)/3
print (f'A média da turma é {media:.2f}.')

if notal > media:
    print (f'Parabéns (nomel)!')
if nota2 > media:
    print (f'Parabéns (nome2)!')
if nota3 > media:
    print (f'Parabéns (nome3)!')