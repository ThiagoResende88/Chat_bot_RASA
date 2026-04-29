# 📍 GeoPonto - Chatbot de Suporte (Rasa)

Este é um projeto de chatbot desenvolvido utilizando o framework **Rasa** para automatizar o suporte técnico e tirar dúvidas de usuários do sistema **GeoPonto** (Controle de Ponto por Geolocalização).

## 🚀 Funcionalidades

- **Saudação e FAQ:** Responde dúvidas comuns sobre registro de ponto, biometria facial e geofencing.
- **Dúvidas de Negócio:** Explica o funcionamento do raio de 50 metros e a necessidade de 2FA.
- **Sistema de Chamados (Forms):** Coleta informações do usuário (nome, e-mail, tipo de problema e descrição) para registrar um ticket de suporte.
- **Confirmação de Chamado:** Uma Action customizada em Python processa os dados do formulário e confirma o registro.
- **Interface Web Personalizada:** Interface azulada seguindo a identidade visual do GeoPonto para testes integrados.

## 📁 Estrutura do Projeto

```text
trabalho 1ºBi/
├── actions/
│   └── actions.py          # Lógica de resumo de chamados (Python)
├── data/
│   ├── nlu.yml            # Exemplos de treinamento (Intents de suporte)
│   ├── rules.yml          # Regras para FAQs e ativação de formulário
│   └── stories.yml        # Fluxos de conversação típicos
├── chat.html              # Interface de chat temática GeoPonto
├── config.yml             # Configurações do pipeline de NLP
├── domain.yml             # Domínio: intents, entities, slots e responses
├── endpoints.yml          # Configuração do Action Server
└── credentials.yml        # Credenciais para conectores
```

## 🛠️ Tecnologias Utilizadas

- **Rasa Open Source:** Framework para construção de IA conversacional.
- **Python:** Linguagem base para as ações customizadas.
- **YAML:** Formato de configuração dos dados de treinamento.

## 📖 Como Executar

### 1. Requisitos
Certifique-se de ter o Rasa instalado:
```bash
pip install rasa
```

### 2. Treinar o Modelo
Dentro da pasta `trabalho 1ºBi`, execute:
```bash
rasa train
```

### 3. Iniciar o Servidor de Ações
Em um terminal separado, inicie o servidor de ações:
```bash
rasa run actions
```

### 4. Iniciar o Bot
Para testar pela interface web:
```bash
rasa run --cors "*" --enable-api
```
Em seguida, abra o arquivo `chat.html` no seu navegador.

---
*Projeto adaptado para o ecossistema GeoPonto como parte da disciplina de PLN.*
