"""グラフ生成ツール"""

import matplotlib
matplotlib.use('Agg')  # バックエンドを設定
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Any
import io
import base64


class ChartGenerator:
    """グラフ生成"""
    
    def __init__(self, design_guidelines: Dict[str, Any]):
        """
        Args:
            design_guidelines: design_guidelines.yamlの内容
        """
        self.colors = design_guidelines['colors']
        self.fonts = design_guidelines['fonts']
        self.charts = design_guidelines['charts']
        
        # 日本語フォント設定
        plt.rcParams['font.family'] = self.fonts['body']['family']
        sns.set_style("whitegrid")
    
    def generate_bar_chart(
        self,
        data: Dict[str, float],
        title: str,
        xlabel: str,
        ylabel: str
    ) -> str:
        """
        棒グラフを生成
        
        Args:
            data: データ（ラベル -> 値）
            title: タイトル
            xlabel: X軸ラベル
            ylabel: Y軸ラベル
        
        Returns:
            Base64エンコードされた画像データ
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        labels = list(data.keys())
        values = list(data.values())
        
        ax.bar(labels, values, color=self.colors['primary'], alpha=self.charts['bar']['alpha'])
        ax.set_title(title, fontsize=self.fonts['title']['size'], fontweight=self.fonts['title']['weight'])
        ax.set_xlabel(xlabel, fontsize=self.fonts['label']['size'])
        ax.set_ylabel(ylabel, fontsize=self.fonts['label']['size'])
        ax.grid(True, color=self.colors['grid'], linestyle='--', alpha=0.5)
        
        return self._fig_to_base64(fig)
    
    def generate_line_chart(
        self,
        data: Dict[str, List[float]],
        title: str,
        xlabel: str,
        ylabel: str
    ) -> str:
        """
        折れ線グラフを生成
        
        Args:
            data: データ（系列名 -> 値のリスト）
            title: タイトル
            xlabel: X軸ラベル
            ylabel: Y軸ラベル
        
        Returns:
            Base64エンコードされた画像データ
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        for series_name, values in data.items():
            ax.plot(values, label=series_name, linewidth=self.charts['line']['width'],
                   marker=self.charts['line']['marker'], markersize=self.charts['line']['markersize'])
        
        ax.set_title(title, fontsize=self.fonts['title']['size'], fontweight=self.fonts['title']['weight'])
        ax.set_xlabel(xlabel, fontsize=self.fonts['label']['size'])
        ax.set_ylabel(ylabel, fontsize=self.fonts['label']['size'])
        ax.legend()
        ax.grid(True, color=self.colors['grid'], linestyle='--', alpha=0.5)
        
        return self._fig_to_base64(fig)
    
    def _fig_to_base64(self, fig) -> str:
        """FigureをBase64エンコード"""
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close(fig)
        return img_base64

