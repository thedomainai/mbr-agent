"""BigQuery連携クライアント"""

from google.cloud import bigquery
from google.oauth2 import service_account
from typing import Dict, List, Any
import json


class BigQueryClient:
    """BigQueryクライアント"""
    
    def __init__(self, credentials_path: str, project_id: str, dataset_id: str):
        """
        Args:
            credentials_path: サービスアカウント認証情報のパス
            project_id: プロジェクトID
            dataset_id: データセットID
        """
        self.credentials = service_account.Credentials.from_service_account_file(
            credentials_path
        )
        self.client = bigquery.Client(credentials=self.credentials, project=project_id)
        self.project_id = project_id
        self.dataset_id = dataset_id
    
    def insert_execution_log(self, execution_data: Dict[str, Any]):
        """
        実行ログを挿入
        
        Args:
            execution_data: 実行データ
        """
        table_id = f"{self.project_id}.{self.dataset_id}.mbr_executions"
        table = self.client.get_table(table_id)
        
        rows_to_insert = [execution_data]
        errors = self.client.insert_rows_json(table, rows_to_insert)
        
        if errors:
            raise Exception(f"BigQuery insert errors: {errors}")
    
    def insert_issue_logs(self, issue_data: List[Dict[str, Any]]):
        """
        論点KPIログを挿入
        
        Args:
            issue_data: 論点KPIデータのリスト
        """
        table_id = f"{self.project_id}.{self.dataset_id}.mbr_issues"
        table = self.client.get_table(table_id)
        
        errors = self.client.insert_rows_json(table, issue_data)
        
        if errors:
            raise Exception(f"BigQuery insert errors: {errors}")

