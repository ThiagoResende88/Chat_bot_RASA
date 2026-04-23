from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Tabela de preços para o cálculo
PRECO_PIZZA ={
    "calabresa": {"pequena": 25, "média":35, "grande":50},
    "margherita": {"pequena": 20, "média":30, "grande":45},
    "portuguesa": {"pequena": 25, "média":35, "grande":50},
    "mussarela": {"pequena": 35, "média":45, "grande":60},
}

class ActionResumoPedido(Action):
    def name(self) -> Text:
        return "action_resumo_pedido"
    
    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        
        # Recuperando slots que o formulário coletou
        sabor = tracker.get_slot("sabor_pizza")
        tamanho = tracker.get_slot("tamanho_pizza")
        quantidade = tracker.get_slot("quantidade") or "1"

        # Normalizando texto para busca no dicionário
        sabor_lower = sabor.lower() if sabor else ""
        tamanho_lower = tamanho.lower() if tamanho else ""

        # Buscando o preço
        preco_unitario = PRECO_PIZZA.get(sabor_lower, {}).get(tamanho_lower)

        try:
            qtd = int(quantidade)
        except (ValueError, TypeError):
            qtd = 1
        
        if preco_unitario:
            total = preco_unitario * qtd
            msg = (
                f"🍕 **Resumo do Pedido**\n"
                f"- Pizza: {sabor.capitalize()}\n"
                f"- Tamanho: {tamanho.capitalize()}\n"
                f"- Quantidade: {qtd}\n"
                f"- **Total: R$ {total:.2f}**\n\n"
                f"Confirma o seu pedido?"
            )
        else:
            msg = (
                f"🍕 **Resumo do Pedido**\n"
                f"- Pizza: {sabor.capitalize()}\n"
                f"- Tamanho: {tamanho.capitalize()}\n"
                f"- Quantidade: {qtd}\n\n"
                f"Infelizmente não encontrei o preço para essa combinação, mas gostaria de confirmar?"
            )
        
        dispatcher.utter_message(text=msg)
        return []
