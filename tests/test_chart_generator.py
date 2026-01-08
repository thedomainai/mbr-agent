"""グラフ生成のテスト"""

import pytest
from tools.chart_generator import ChartGenerator


def test_chart_generator_initialization():
    """グラフ生成器の初期化テスト"""
    design_guidelines = {
        'colors': {
            'primary': '#1f77b4',
            'background': '#ffffff'
        },
        'fonts': {
            'title': {'family': 'Noto Sans JP', 'size': 24, 'weight': 'bold'},
            'body': {'family': 'Noto Sans JP', 'size': 14, 'weight': 'normal'},
            'label': {'family': 'Noto Sans JP', 'size': 12, 'weight': 'normal'}
        },
        'charts': {
            'bar': {'width': 0.6, 'alpha': 0.8},
            'line': {'width': 2, 'marker': 'o', 'markersize': 6}
        }
    }
    generator = ChartGenerator(design_guidelines)
    assert generator.colors == design_guidelines['colors']
    assert generator.fonts == design_guidelines['fonts']


def test_generate_bar_chart():
    """棒グラフ生成テスト"""
    # TODO: 実装
    pass


def test_generate_line_chart():
    """折れ線グラフ生成テスト"""
    # TODO: 実装
    pass

