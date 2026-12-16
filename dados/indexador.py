from os import system
system('cls')

from pathlib import Path
import json

def index_tema():
    caminho_extensao = Path.home() / '.vscode' / 'extensions'
    
    lista_temas_vscode = []

    if not caminho_extensao.exists():
        print('Esse caminho não existe')
        return []
    
    for package in caminho_extensao.glob('*/package.json'):
        dados = json.loads(package.read_text(encoding='utf-8'))
        nome_extensao = dados.get('name' , 'Sem nome')
        temas = dados.get('contributes' , {}).get('themes',[])
        
        extensao = {
            'name': nome_extensao,
            'variacoes' : []
        }    
        
        
        if temas:
            
            for tema in temas:
                temas_vscode = {}
                extensao['name'] = nome_extensao
                temas_vscode['label'] = nome_tema = tema.get('label')
                temas_vscode['uiTheme'] = tipo_tema = tema.get('uiTheme')
                temas_vscode['path'] = caminho_arquivo_tema = tema.get('path')
                
                extensao['variacoes'].append(temas_vscode)
            lista_temas_vscode.append(extensao)
                
            
    return lista_temas_vscode
