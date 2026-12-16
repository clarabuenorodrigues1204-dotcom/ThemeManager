from os import system
system('cls')

from time import sleep
from interface import menu_variacoes
from settings.save_config import salvar_config
from settings.gerenciar_config_vscode import alterar_tema_vscode
from interface.menu_temas import escolha_tema
from dados.indexador import index_tema

def main():
    tema_escolhido = escolha_tema(index_tema())
    

    variacao_escolhida = menu_variacoes.escolha_variacao(tema_escolhido)

    alterar_tema_vscode(variacao_escolhida["label"])

    salvar_config(tema_escolhido, variacao_escolhida)

    
    
    print( "-" * 40)
    print('Aplicando....')
    print(f'Seu tema atual é: {variacao_escolhida["label"]}')
    sleep(1)
    
    
main()



aaaaaaa