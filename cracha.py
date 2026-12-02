print("Vamos criar seu chachá de Dev!")
print()
print()

nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade: '))
linguagem = input('Digite sua linguagem de programação favorita:')


print('--------------------------------------------------')
print()
print('Crachá do Dev 🧑‍💻')
print()
print('Nome: ' + nome)
print()
print('Idade: ' + str(idade))
print()
print('Linguagem de programação favorita: ' + linguagem)
if linguagem.lower()=='python':
    print('🐍')
elif linguagem.lower()=='java':
    print('☕')
elif linguagem.lower()=='javascript':
    print('🟨')
elif linguagem.lower()=='c#':
    print('🎯')
elif linguagem.lower()=='c++':
    print('➕➕')
elif linguagem.lower()=='ruby':
    print('💎')
elif linguagem.lower()=='php':
    print('🐘')
elif linguagem.lower()=='go':
    print('🐹')
elif linguagem.lower()=='rust':
    print('🦀')
elif linguagem.lower()=='kotlin':
    print('🤖')
elif linguagem.lower()=='swift':
    print('🦅')
elif linguagem.lower()=='typescript':
    print('🔷')
elif linguagem.lower()=='html':
    print('Você gosta de front-end e não é um programadoer de verdade! 😎')
print()
print('--------------------------------------------------')
