"""予実差異計算のテスト"""

import pytest
from tools.variance_calculator import VarianceCalculator


def test_calculate_variance():
    """予実差異率の計算テスト"""
    thresholds = {
        'variance_threshold_percent': 5.0,
        'pareto_threshold_percent': 80.0
    }
    calculator = VarianceCalculator(thresholds)
    
    # 正常ケース
    variance = calculator.calculate_variance(actual=105, budget=100)
    assert variance == 5.0
    
    # マイナス差異
    variance = calculator.calculate_variance(actual=95, budget=100)
    assert variance == -5.0


def test_filter_issue_kpis():
    """論点KPI抽出テスト"""
    thresholds = {
        'variance_threshold_percent': 5.0,
        'pareto_threshold_percent': 80.0
    }
    calculator = VarianceCalculator(thresholds)
    
    kpi_values = {
        'kpi1': {'actual': 105, 'budget': 100},  # 5%差異
        'kpi2': {'actual': 103, 'budget': 100},  # 3%差異（閾値未満）
        'kpi3': {'actual': 110, 'budget': 100},  # 10%差異
    }
    
    issue_kpis = calculator.filter_issue_kpis(kpi_values)
    assert len(issue_kpis) == 2
    assert issue_kpis[0]['kpi_name'] in ['kpi1', 'kpi3']
    assert issue_kpis[1]['kpi_name'] in ['kpi1', 'kpi3']

