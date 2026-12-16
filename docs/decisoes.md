# Decisões do Projeto

Registro das principais decisões tomadas durante o desenvolvimento do ThemeManager.

---

## Decisão herdada da primeira versão do projeto — julho/2026

### Uso de JSON para armazenamento de dados

- A primeira versão do ThemeManager adotou arquivos JSON para armazenar informações do projeto.
- Essa abordagem foi mantida na reorganização da versão atual.

Arquivos utilizados:

- `estado_atual.json` → armazena as escolhas do usuário.
- `settings.json` → arquivo de configuração do VS Code, atualizado pelo programa.
- Arquivos JSON de dados → utilizados inicialmente para armazenar informações sobre temas e variações.

**Motivo:**

Utilizar uma estrutura simples, legível e fácil de editar, permitindo separar os dados da lógica do programa.

---

## 24/07/2026

### Reorganização do repositório

- Criado novo repositório.
- Removidas pastas duplicadas.
- Código antigo mantido como backup.
- Projeto reorganizado em módulos.

**Motivo:**

Melhorar a organização do projeto e preparar a estrutura para futuras funcionalidades.

---

## Aproximadamente 05/08/2026

### Sistema de validação das escolhas do usuário

- Implementada validação das opções escolhidas pelo usuário.
- O programa verifica se a opção informada corresponde a uma opção disponível.

**Motivo:**

Evitar erros durante a execução e melhorar a experiência do usuário.

---

## 06/08/2026

### Criação de sistema de variações de temas

- Adicionado suporte para temas com diferentes variações.
- O usuário primeiro escolhe o tema e depois seleciona sua variação.

Fluxo:

```text
Escolha do tema
       ↓
Escolha da variação
       ↓
Salvar configuração
```

**Motivo:**

Permitir maior flexibilidade na escolha dos temas e preparar o projeto para temas com múltiplas versões.

---

## 07/08/2026

### Documentação do projeto

- Criados arquivos de documentação:
  - `funcionamento.md`
  - `roadmap.md`
  - `ideias.md`
  - `decisoes.md`

**Motivo:**

Registrar o funcionamento atual, planejamento futuro e decisões tomadas durante o desenvolvimento.

---

## Reorganização dos arquivos e módulos

### Padronização e organização

- Movido `interface_variacao.json` para a pasta `dados`.
- Movido `config.json` para a pasta `settings`.
- Renomeados arquivos:
  - `interface_variacao.json` → `dados_variacao.json`
  - `temas.py` → `dados_temas.py`
  - `vscode_config.py` → `gerenciar_config_vscode.py`
  - `config.json` → `estado_atual.json`
- Padronizadas as funções `escolha_tema()` e `escolha_variacao()`.

**Motivo:**

Manter uma estrutura de arquivos mais organizada, nomes consistentes e responsabilidades bem definidas entre os módulos.

---

## Dezembro/2026

### Indexação automática de temas instalados no VS Code

- Implementado um indexador utilizando `pathlib` para localizar as extensões instaladas no VS Code.
- Utilizado o arquivo `package.json` de cada extensão para identificar os temas disponíveis.
- Implementada a leitura dos dados JSON das extensões.
- Criado agrupamento das variações de acordo com suas respectivas extensões.
- Eliminada a necessidade de manter manualmente uma lista de temas e variações.
- Adaptados os menus de seleção para trabalhar com a nova estrutura de dados.

**Motivo:**

Evitar que o catálogo de temas fique desatualizado quando o usuário instala ou desinstala extensões no VS Code.

Com a indexação automática, o ThemeManager identifica os temas disponíveis durante sua inicialização, tornando o catálogo dinâmico e reduzindo a manutenção manual dos dados.

### Nova estrutura de dados

As extensões passaram a ser representadas por dicionários que contêm suas respectivas variações.

Exemplo:

```python
{
    "name": "theme-dracula",
    "variacoes": [
        {
            "label": "Dracula Theme",
            "uiTheme": "vs-dark",
            "path": "./theme/dracula.json"
        },
        {
            "label": "Dracula Theme Soft",
            "uiTheme": "vs-dark",
            "path": "./theme/dracula-soft.json"
        }
    ]
}
```

### Novo fluxo de funcionamento

```text
Inicialização do programa
          ↓
Indexação das extensões instaladas
          ↓
Identificação dos temas disponíveis
          ↓
Agrupamento das variações por extensão
          ↓
Menu de seleção de temas
          ↓
Menu de seleção de variações
          ↓
Aplicação do tema no VS Code
          ↓
Atualização da configuração
```

**Resultado:**

O ThemeManager deixou de depender de catálogos estáticos mantidos manualmente e passou a identificar dinamicamente os temas instalados no VS Code.