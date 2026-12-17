n1 = float (input('Digite um número: '))
a = n1 - 1
s = n1 +1
print ('Seu sucessor é {} e seu antecessor é {}'.format(s, a))

# outra opção com uma variavel, importante saber que pode colocar a operação entre parenteses em vez de usar uma variavel para cada operação
n1 = int (input('Digite um número: '))
print ('Seu sucessor é {} e seu antecessor é {}'.format( (n1 + 1), (n1 - 1)))