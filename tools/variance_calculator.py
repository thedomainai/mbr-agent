"""予実差異計算ツール"""

from typing import Dict, List, Any
import yaml


class VarianceCalculator:
    """予実差異計算"""
    
    def __init__(self, thresholds: Dict[str, Any]):
        """
        Args:
            thresholds: thresholds.yamlの内容
        """
        self.variance_threshold = thresholds['variance_threshold_percent']
        self.pareto_threshold = thresholds['pareto_threshold_percent']
    
    def calculate_variance(self, actual: float, budget: float) -> float:
        """
        予実差異率を計算
        
        Args:
            actual: 実績値
            budget: 予算値
        
        Returns:
            予実差異率（%）
        """
        if budget == 0:
            return 0.0
        return ((actual - budget) / budget) * 100
    
    def filter_issue_kpis(
        self,
        kpi_values: Dict[str, Dict[str, float]]
    ) -> List[Dict[str, Any]]:
        """
        論点KPIを抽出（5%ルール）
        
        Args:
            kpi_values: KPI名 -> {actual: float, budget: float}
        
        Returns:
            論点KPIリスト
        """
        issue_kpis = []
        for kpi_name, values in kpi_values.items():
            variance = self.calculate_variance(
                values['actual'],
                values['budget']
            )
            if abs(variance) >= self.variance_threshold:
                issue_kpis.append({
                    'kpi_name': kpi_name,
                    'actual': values['actual'],
                    'budget': values['budget'],
                    'variance': variance
                })
        return issue_kpis
    
    def apply_pareto_rule(
        self,
        parent_variance: float,
        child_kpis: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        パレート則を適用（80%ルール）
        
        Args:
            parent_variance: 親KPIの差異
            child_kpis: 子KPIリスト
        
        Returns:
            80%を占める子KPIリスト
        """
        # 差異の絶対値でソート
        sorted_children = sorted(
            child_kpis,
            key=lambda x: abs(x['variance']),
            reverse=True
        )
        
        cumulative = 0
        pareto_kpis = []
        target = abs(parent_variance) * (self.pareto_threshold / 100)
        
        for child in sorted_children:
            cumulative += abs(child['variance'])
            pareto_kpis.append(child)
            if cumulative >= target:
                break
        
        return pareto_kpis

