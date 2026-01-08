"""Google Chat API連携クライアント"""

import requests
from typing import Dict, List, Any


class ChatClient:
    """Google Chat APIクライアント（Webhook）"""
    
    def __init__(self, webhook_url: str):
        """
        Args:
            webhook_url: Google Chat Webhook URL
        """
        self.webhook_url = webhook_url
    
    def send_question(
        self,
        question: str,
        choices: List[str]
    ) -> bool:
        """
        質問を送信
        
        Args:
            question: 質問文
            choices: 選択肢リスト
        
        Returns:
            送信成功かどうか
        """
        # 選択肢をフォーマット
        choices_text = "\n".join([f"{i+1}. {choice}" for i, choice in enumerate(choices)])
        message = f"{question}\n\n{choices_text}"
        
        payload = {
            "text": message
        }
        
        try:
            response = requests.post(self.webhook_url, json=payload)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"Error sending question: {e}")
            return False

