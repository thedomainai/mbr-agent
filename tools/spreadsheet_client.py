"""Google Spreadsheet API連携クライアント"""

from google.oauth2 import service_account
from googleapiclient.discovery import build
from typing import Dict, List, Any
import yaml


class SpreadsheetClient:
    """Google Spreadsheet APIクライアント"""
    
    def __init__(self, credentials_path: str):
        """
        Args:
            credentials_path: サービスアカウント認証情報のパス
        """
        self.credentials = service_account.Credentials.from_service_account_file(
            credentials_path,
            scopes=['https://www.googleapis.com/auth/spreadsheets.readonly']
        )
        self.service = build('sheets', 'v4', credentials=self.credentials)
    
    def read_range(
        self,
        spreadsheet_id: str,
        sheet_name: str,
        range_name: str
    ) -> List[List[Any]]:
        """
        Spreadsheetからデータを読み込む
        
        Args:
            spreadsheet_id: Spreadsheet ID
            sheet_name: シート名
            range_name: 範囲（例: "A1:Z1000"）
        
        Returns:
            データの2次元配列
        """
        range_full = f"{sheet_name}!{range_name}"
        result = self.service.spreadsheets().values().get(
            spreadsheetId=spreadsheet_id,
            range=range_full
        ).execute()
        return result.get('values', [])
    
    def read_data_source(self, data_source_config: Dict[str, Any]) -> List[List[Any]]:
        """
        データソース設定からデータを読み込む
        
        Args:
            data_source_config: data_sources.yamlのエントリ
        
        Returns:
            データの2次元配列
        """
        return self.read_range(
            spreadsheet_id=data_source_config['spreadsheet_id'],
            sheet_name=data_source_config['sheet_name'],
            range_name=data_source_config['range']
        )

