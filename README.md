# 🍕 Pizzaria DSM - Chatbot (Rasa)

Este é um projeto de chatbot desenvolvido utilizando o framework **Rasa** para automatizar o atendimento de uma pizzaria. O bot é capaz de apresentar o cardápio, processar pedidos de pizza (sabor, tamanho e quantidade) e calcular o valor total utilizando ações personalizadas.

## 🚀 Funcionalidades

- **Saudação e Despedida:** Interação amigável com o usuário.
- **Exibição de Cardápio:** Apresenta os sabores disponíveis e a tabela de preços.
- **Sistema de Pedidos (Forms):** Utiliza formulários inteligentes para garantir que o sabor, o tamanho e a quantidade sejam informados.
- **Cálculo de Preço Automático:** Uma Action customizada em Python processa o pedido e retorna o valor total baseado em uma tabela de preços interna.
- **Interface Web:** Inclui um arquivo `chat.html` para integração e teste visual.

## 📁 Estrutura do Projeto

```text
trabalho 1ºBi/
├── actions/
│   └── actions.py          # Lógica de cálculo de preços (Python)
├── data/
│   ├── nlu.yml            # Exemplos de treinamento de intenções
│   ├── rules.yml          # Regras de negócio e diálogos curtos
│   └── stories.yml        # Exemplos de fluxos de conversa
├── chat.html              # Interface de chat para o navegador
├── config.yml             # Configurações do pipeline de NLP do Rasa
├── domain.yml             # Definição de intents, entities, slots e responses
├── endpoints.yml          # Configuração dos endpoints (Action Server)
└── credentials.yml        # Credenciais para conectores (Socket.io, etc)
```

## 🛠️ Tecnologias Utilizadas

- **Rasa Open Source:** Framework para construção de IA conversacional.
- **Python:** Linguagem base para as ações customizadas.
- **YAML:** Formato de configuração dos dados de treinamento.

## 📖 Como Executar

### 1. Requisitos
Certifique-se de ter o Rasa instalado no seu ambiente Python:
```bash
pip install rasa
```

### 2. Treinar o Modelo
Dentro da pasta `trabalho 1ºBi`, execute:
```bash
rasa train
```

### 3. Iniciar o Servidor de Ações
Em um terminal separado, inicie o servidor que calcula os preços:
```bash
rasa run actions
```

### 4. Iniciar o Bot
Você pode testar pelo terminal:
```bash
rasa shell
```
Ou iniciar o servidor para uso com o `chat.html`:
```bash
rasa run --cors "*" --enable-api
```

## 🍕 Sabores e Preços (Exemplos)
O bot possui uma tabela de preços interna para:
- **Calabresa, Margherita, Portuguesa e Mussarela.**
- Tamanhos: **Pequena, Média e Grande.**

---
*Projeto desenvolvido para a disciplina de Processamento de Linguagem Natural (PLN).*
