from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionResumoChamado(Action):
    def name(self) -> Text:
        return "action_resumo_chamado"
    
    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        
        # Recuperando slots que o formulário coletou
        nome = tracker.get_slot("nome")
        email = tracker.get_slot("email")
        tipo_problema = tracker.get_slot("tipo_problema")
        descricao = tracker.get_slot("descricao")

        msg = (
            f"✅ **Chamado Registrado com Sucesso**\n\n"
            f"👤 **Usuário:** {nome}\n"
            f"📧 **E-mail:** {email}\n"
            f"📁 **Assunto:** {tipo_problema}\n"
            f"📝 **Descrição:** {descricao}\n\n"
            f"Nossa equipe técnica analisará o caso e entrará em contato em até 24 horas. "
            f"Obrigado por utilizar o GeoPonto!"
        )
        
        dispatcher.utter_message(text=msg)
        return []
