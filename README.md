# MBR自動化 Agentic AI

Monthly Business Review（MBR）資料を自動生成するAgentic AIシステム。

## 概要

- **設計思想**: フレームワーク層（固定） + 実行層（LLM自由度高め）
- **品質担保**: QA Agent + 再生成ループ（最大3回）
- **対象**: 15チーム（段階展開）

## セットアップ

### 1. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 2. Google Cloud認証設定

```bash
cp config/google_auth.yaml.example config/google_auth.yaml
# google_auth.yamlを編集してサービスアカウント情報を設定
```

### 3. 部門設定

```bash
# EC営業チームの設定例
departments/ec_sales/kpi_structure.yaml  # KPIツリー定義
departments/ec_sales/data_sources.yaml   # データソース設定
```

## 実行

```bash
# 基本実行
claude-code run mbr-agent --department ec_sales --year_month 2025-01

# テスト実行
claude-code run mbr-agent --department ec_sales --year_month 2025-01 --dry_run true
```

## ドキュメント

- [アーキテクチャ選定結論](docs/architecture-decision.md)
- [実装計画書](docs/implementation-plan.md)
- [Orchestrator指示書](CLAUDE.md)

## ライセンス

[LICENSE](LICENSE)

