print('Olá! Eu sou sua assistente Amanda. O que você quer fazer hoje?')

comando = input('Digite um comando: ')

match comando:
    case 'oi' | 'olá':
        print('Olá, como vai você?')
    case 'tchau' | 'adeus' | 'sair':
        print('Até mais! Foi um prazer falar com você!')
    case 'piada':
        print('Sabe qual o padroeiro dos programadores? São Login! 😂😂')
    case 'tempo' | 'clima' | 'previsão do tempo':
        print('Está chovendo e fazendo muuuuuuito calor! 🥵⛈️☔')
    case _:
        print('Desculpe, não entendi o comando. Tente novamente!')