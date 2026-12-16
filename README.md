# 🎨 ThemeManager

Um gerenciador de temas para o Visual Studio Code desenvolvido em Python.

## 📖 Sobre o projeto

O **ThemeManager** é um projeto criado com o objetivo de automatizar a troca de temas do Visual Studio Code de forma simples e organizada.

A ideia surgiu durante meus estudos de Python, quando percebi que poderia transformar um processo manual — alterar o tema diretamente nas configurações do VS Code — em uma aplicação capaz de realizar essa tarefa de forma prática e automática.

Além de resolver esse problema, o projeto foi desenvolvido para colocar em prática conceitos fundamentais de programação, como modularização, manipulação de arquivos JSON, funções, validação de dados e organização de projetos.

Esta é a **versão 1.0** do ThemeManager, desenvolvida inteiramente em Python e com interface via terminal.

---

## ✨ Funcionalidades

- Seleção de temas pelo terminal.
- Identificação automática dos temas instalados no Visual Studio Code.
- Leitura dos arquivos `package.json` das extensões instaladas.
- Organização das variações disponíveis para cada tema.
- Seleção de variações de temas pelo terminal.
- Validação das entradas do usuário.
- Alteração automática do tema do Visual Studio Code.
- Atualização do arquivo `settings.json` do VS Code.
- Registro do último tema selecionado pelo ThemeManager.
- Código organizado em módulos para facilitar a manutenção.

---

## 🛠️ Tecnologias utilizadas

- Python
- JSON
- pathlib
- Visual Studio Code
- Git e GitHub

---

## 📁 Estrutura do projeto

```text
ThemeManager/
│
├── dados/
│   └── indexador.py
│
├── docs/
│   ├── funcionamento.md
│   ├── roadmap.md
│   └── decisoes.md
│
├── interface/
│   ├── menu_temas.py
│   └── menu_variacoes.py
│
├── settings/
│   ├── estado_atual.json
│   ├── save_config.py
│   └── gerenciar_config_vscode.py
│
├── assets/
│   └── imagens/
│
├── main.py
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Como executar

1. Clone este repositório.
2. Acesse a pasta do projeto.
3. Execute o comando:

```bash
python main.py
```

4. Escolha um tema disponível no terminal.
5. Escolha a variação desejada.
6. O ThemeManager aplicará automaticamente o tema selecionado no Visual Studio Code.

---

## 📸 Demonstração

#### Menu de Temas

![Menu do ThemeManager](./assets/imagens/menu-themesmanager.png)

### Menu de seleção de variações

![Menu de seleção de variações](assets/imagens/Varia%C3%A7%C3%B5es-menu.png)
---

## 📚 O que aprendi durante o desenvolvimento do ThemeManager

Este projeto foi fundamental para consolidar e desenvolver conhecimentos em:

- Organização de projetos em múltiplos módulos.
- Criação e utilização de funções.
- Passagem de parâmetros e retorno de valores.
- Manipulação de arquivos JSON.
- Leitura e escrita de arquivos.
- Validação de entradas do usuário.
- Utilização da biblioteca pathlib.
- Leitura e interpretação de arquivos de configuração.
- Estruturação de projetos em Python.
- Utilização de Git e GitHub para controle de versão.

Além dos aspectos técnicos, o desenvolvimento do ThemeManager também me ajudou a compreender melhor a importância de planejar o fluxo de um sistema antes da implementação, utilizando fluxogramas e diagramas para organizar responsabilidades e estruturar o código.

---

## 📌 Status do projeto

O ThemeManager foi desenvolvido como um projeto de estudos em Python e teve sua versão 1.0 concluída.

O projeto encontra-se atualmente **sem desenvolvimento ativo**, mas seu código e sua documentação permanecem disponíveis para consulta.

---

## 👩‍💻 Autor

Desenvolvido por **Clara Bueno** como projeto de estudos em Python.

Este projeto representa parte da minha evolução nos estudos de programação, permitindo colocar em prática conceitos de lógica, organização de código e desenvolvimento de software.