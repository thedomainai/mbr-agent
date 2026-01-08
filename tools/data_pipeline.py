"""3層データパイプライン実装"""

import pandas as pd
from typing import Dict, List, Any
import yaml


class DataPipeline:
    """3層データパイプライン（Raw → Virtual → Semantic）"""
    
    def __init__(self):
        self.raw_layer = {}
        self.virtual_layer = {}
        self.semantic_layer = {}
    
    def load_raw_layer(self, data_sources: Dict[str, Any], spreadsheet_client):
        """
        Raw Layer: Spreadsheetから生データを取得
        
        Args:
            data_sources: data_sources.yamlの内容
            spreadsheet_client: SpreadsheetClientインスタンス
        """
        for source_id, config in data_sources.items():
            data = spreadsheet_client.read_data_source(config)
            # ヘッダー行を取得
            if data:
                headers = data[0]
                rows = data[1:]
                df = pd.DataFrame(rows, columns=headers)
                self.raw_layer[source_id] = df
    
    def build_virtual_layer(self, data_sources: Dict[str, Any]):
        """
        Virtual Layer: データを結合・正規化
        
        Args:
            data_sources: data_sources.yamlの内容
        """
        # キーカラムで結合・正規化
        # 実装はデータソースの構造に依存
        for source_id, df in self.raw_layer.items():
            # 正規化処理（例: 日付の変換、型の変換など）
            config = data_sources[source_id]
            if 'column_types' in config:
                for col, dtype in config['column_types'].items():
                    if col in df.columns:
                        if dtype == 'date':
                            df[col] = pd.to_datetime(df[col])
                        elif dtype == 'float':
                            df[col] = pd.to_numeric(df[col], errors='coerce')
                        elif dtype == 'integer':
                            df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
            self.virtual_layer[source_id] = df
    
    def build_semantic_layer(self, kpi_structure: Dict[str, Any]):
        """
        Semantic Layer: KPIツリー構造を構築
        
        Args:
            kpi_structure: kpi_structure.yamlの内容
        """
        # KPIツリーを構築
        # 実装はKPI構造に依存
        self.semantic_layer = kpi_structure['kpi_tree']
    
    def get_semantic_layer(self) -> Dict[str, Any]:
        """Semantic Layerを取得"""
        return self.semantic_layer

