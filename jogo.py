#JOgo em que a pessoa começa com 20 de vida e começa ali uma caminhada com tudo q eu queira 
import  definicoes

definicoes.clear()
print("Bem vindo ao jogo!")
jogar = input("Deseja jogar? (s/n)").upper() .strip()
if jogar == "S" or jogar == "SIM":
    print("Ótimo! Vamos começar!")
    definicoes.esperar(2)
    definicoes.clear()
    vida = 20 
    caminho1 = input("Você tem 20 de vida, e está em uma floresta escura, não consegue ver nada a sua frente, mas tem um mapa com 3 caminhos, qual caminnho voce escolhe (1, 2 ou 3) ? ")
    if caminho1 == "1": 
        print("Você escolheu o caminho 1, e caiu em uma valeta, perdendo 2 de vida")
        vida = vida -2 
        print(vida)
        voltar = input("Deseja voltar para o início? (s/n)").upper() .strip()

    
    
    
    
    
    
    
    
    
    
    
    
    
    else: 
    exit()