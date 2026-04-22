import os
import requests
from typing import Dict, Any, List

class OpenFinanceService:
    """
    Serviço dedicado à integração com APIs bancárias (Open Finance / PSD2).
    Futuramente, conecte aqui os endpoints de bancos como Itaú, Nubank, Banco do Brasil.
    """
    def __init__(self):
        # As credenciais virão do arquivo .env no futuro
        self.client_id = os.getenv("OPEN_FINANCE_CLIENT_ID")
        self.client_secret = os.getenv("OPEN_FINANCE_CLIENT_SECRET")
        self.base_url = "https://api.banco.com.br/open-banking/v1" # Exemplo

    def authenticate(self) -> str:
        """
        Gera o token OAuth2 necessário para as requisições bancárias.
        """
        # Exemplo de fluxo OAuth2 Client Credentials
        # payload = {"grant_type": "client_credentials"}
        # response = requests.post(f"{self.base_url}/token", data=payload, auth=(self.client_id, self.client_secret))
        # return response.json().get("access_token")
        return "token_simulado_123"

    def fetch_transactions(self, account_id: str) -> List[Dict[str, Any]]:
        """
        Busca o extrato e as transações de uma conta específica.
        """
        token = self.authenticate()
        headers = {"Authorization": f"Bearer {token}"}
        
        # Simulação de retorno da API do Banco
        # response = requests.get(f"{self.base_url}/accounts/{account_id}/transactions", headers=headers)
        # return response.json()
        
        return [
            {"id": "tx01", "date": "2026-04-21", "amount": -150.00, "description": "Pagamento Fatura", "category": "Cartão"},
            {"id": "tx02", "date": "2026-04-20", "amount": 2500.00, "description": "Recebimento Cliente", "category": "Renda"}
        ]