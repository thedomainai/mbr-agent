"""データパイプラインのテスト"""

import pytest
from tools.data_pipeline import DataPipeline


def test_data_pipeline_initialization():
    """データパイプラインの初期化テスト"""
    pipeline = DataPipeline()
    assert pipeline.raw_layer == {}
    assert pipeline.virtual_layer == {}
    assert pipeline.semantic_layer == {}


def test_load_raw_layer():
    """Raw Layerの読み込みテスト"""
    # TODO: 実装
    pass


def test_build_virtual_layer():
    """Virtual Layerの構築テスト"""
    # TODO: 実装
    pass


def test_build_semantic_layer():
    """Semantic Layerの構築テスト"""
    # TODO: 実装
    pass

