"""Google Slide API連携クライアント"""

from google.oauth2 import service_account
from googleapiclient.discovery import build
from typing import Dict, List, Any


class SlideClient:
    """Google Slide APIクライアント"""
    
    def __init__(self, credentials_path: str):
        """
        Args:
            credentials_path: サービスアカウント認証情報のパス
        """
        self.credentials = service_account.Credentials.from_service_account_file(
            credentials_path,
            scopes=['https://www.googleapis.com/auth/presentations']
        )
        self.service = build('slides', 'v1', credentials=self.credentials)
    
    def create_presentation(self, title: str) -> str:
        """
        新しいプレゼンテーションを作成
        
        Args:
            title: タイトル
        
        Returns:
            プレゼンテーションID
        """
        presentation = self.service.presentations().create(
            body={'title': title}
        ).execute()
        return presentation.get('presentationId')
    
    def insert_text(
        self,
        presentation_id: str,
        page_id: str,
        element_id: str,
        text: str
    ):
        """
        テキストを挿入
        
        Args:
            presentation_id: プレゼンテーションID
            page_id: ページID
            element_id: 要素ID
            text: 挿入するテキスト
        """
        requests = [{
            'insertText': {
                'objectId': element_id,
                'text': text
            }
        }]
        self.service.presentations().batchUpdate(
            presentationId=presentation_id,
            body={'requests': requests}
        ).execute()
    
    def insert_image(
        self,
        presentation_id: str,
        page_id: str,
        image_url: str,
        x: float,
        y: float,
        width: float,
        height: float
    ):
        """
        画像を挿入
        
        Args:
            presentation_id: プレゼンテーションID
            page_id: ページID
            image_url: 画像URL
            x, y: 位置
            width, height: サイズ
        """
        requests = [{
            'createImage': {
                'url': image_url,
                'elementProperties': {
                    'pageObjectId': page_id,
                    'size': {
                        'width': {'magnitude': width, 'unit': 'PT'},
                        'height': {'magnitude': height, 'unit': 'PT'}
                    },
                    'transform': {
                        'scaleX': 1,
                        'scaleY': 1,
                        'translateX': x,
                        'translateY': y,
                        'unit': 'PT'
                    }
                }
            }
        }]
        self.service.presentations().batchUpdate(
            presentationId=presentation_id,
            body={'requests': requests}
        ).execute()

