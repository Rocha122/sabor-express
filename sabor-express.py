import os

def exibir_nome_do_programa():

    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
      
      
    """)


def exibir_opcoes():
    print("1. Cadastrar restaurante\n")
    print("2.Listar restaurante\n")
    print("3. Ativar restaurante\n")
    print("4. sair\n")

opcao_escolhida=int (input('ESCOLHA UMA OPCAO:'))
def finalizar_app(): 
    os.system('cls')
    print('finalizando o app')


if opcao_escolhida == 1:
   print('cadastrar restaurante')
elif opcao_escolhida == 2:
    print('listar restaurantes')
elif opcao_escolhida == 3:
    print('ativar restaurante')
else:
    finalizar_app()

def main():
    exibir_nome_do_programa()
    exibir_opcoes()

if __name__ == '__main__':  
    main()
