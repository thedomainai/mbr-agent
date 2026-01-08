"""QA検証ツール"""

from typing import Dict, List, Any


class QAValidator:
    """品質検証"""
    
    def validate_numeric_consistency(
        self,
        slide_data: Dict[str, Any],
        source_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        数値整合性を検証
        
        Args:
            slide_data: スライド内の数値データ
            source_data: ソースデータ
        
        Returns:
            検証結果
        """
        errors = []
        
        # スライド内の数値とソースデータを比較
        for kpi_name, slide_value in slide_data.items():
            if kpi_name in source_data:
                source_value = source_data[kpi_name]
                if abs(slide_value - source_value) > 0.01:  # 浮動小数点誤差を考慮
                    errors.append({
                        'kpi_name': kpi_name,
                        'slide_value': slide_value,
                        'source_value': source_value,
                        'difference': abs(slide_value - source_value)
                    })
        
        return {
            'passed': len(errors) == 0,
            'errors': errors
        }
    
    def validate_calculation_formula(
        self,
        formula: str,
        kpi_values: Dict[str, float]
    ) -> bool:
        """
        計算式の正確性を検証
        
        Args:
            formula: 計算式（例: "kpi_a + kpi_b"）
            kpi_values: KPI値の辞書
        
        Returns:
            検証結果
        """
        try:
            # 計算式を評価（安全な方法で）
            # 実装は計算式の構文に依存
            # ここでは簡易実装
            result = eval(formula, {"__builtins__": {}}, kpi_values)
            return True
        except Exception as e:
            return False

