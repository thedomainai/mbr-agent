# 実装計画書

## Phase 1: 基盤実装（優先度: P0）

### 目標
データ取得・変換・予実差異計算の基盤を実装する

### 実装項目

1. **設定ファイル**
   - `config/google_auth.yaml.example`
   - `config/thresholds.yaml`
   - `departments/ec_sales/data_sources.yaml`

2. **ツール実装**
   - `tools/spreadsheet_client.py` - Google Spreadsheet API連携
   - `tools/data_pipeline.py` - 3層パイプライン実装
   - `tools/variance_calculator.py` - 予実差異計算

3. **Agent設定**
   - `agents/data_ingestion.yaml`
   - `agents/diagnosis.yaml`

4. **Skills**
   - `skills/data_source_selection.md`
   - `skills/variance_analysis.md`

### 完了条件
- EC営業チームのKPIデータを取得・変換できる
- 予実差異が正しく計算される

## Phase 2: 原因分析・打ち手策定（優先度: P1）

### 目標
原因特定と打ち手策定の機能を実装する

### 実装項目

1. **Agent設定**
   - `agents/root_cause.yaml`
   - `agents/action_planning.yaml`

2. **Skills**
   - `skills/cause_analysis.md`
   - `skills/question_generation.md`
   - `skills/impact_assessment.md`

3. **ツール実装**
   - `tools/chat_client.py` - Google Chat API連携

### 完了条件
- 原因仮説を生成できる
- 人間への質問を送信できる
- 打ち手を優先順位付けできる

## Phase 3: スライド生成（優先度: P1）

### 目標
Google Slideへの出力機能を実装する

### 実装項目

1. **Agent設定**
   - `agents/slide_generation.yaml`

2. **Skills**
   - `skills/chart_generation.md`

3. **ツール実装**
   - `tools/slide_client.py` - Google Slide API連携
   - `tools/chart_generator.py` - グラフ生成

4. **設定ファイル**
   - `config/design_guidelines.yaml`
   - `departments/ec_sales/slide_template.yaml`

### 完了条件
- グラフが正しく生成される
- スライドにデータが挿入される

## Phase 4: 品質保証・ログ（優先度: P1）

### 目標
品質検証とログ永続化を実装する

### 実装項目

1. **Agent設定**
   - `agents/quality_assurance.yaml`

2. **Skills**
   - `skills/qa_checklist.md`

3. **ツール実装**
   - `tools/qa_validator.py` - 数値整合性チェック
   - `tools/bigquery_client.py` - BigQuery連携

4. **設定ファイル**
   - `config/bigquery_schema.yaml`
   - `config/escalation_rules.yaml`

5. **Examples**
   - `examples/good_analysis.md`
   - `examples/bad_analysis.md`

### 完了条件
- 品質基準を検証できる
- 再生成ループが動作する
- BigQueryにログが保存される

## Phase 5: 他部門展開（優先度: P2）

### 目標
残り14チームの設定を追加する

### 実装項目

1. **部門設定**
   - 各部門の `kpi_structure.yaml`
   - 各部門の `data_sources.yaml`
   - 各部門の `slide_template.yaml`

### 完了条件
- 全15チームでMBR生成が可能

## 実装スケジュール

| Phase | 期間 | 完了予定 |
| --- | --- | --- |
| Phase 1 | 2週間 | 2025-01-22 |
| Phase 2 | 2週間 | 2025-02-05 |
| Phase 3 | 2週間 | 2025-02-19 |
| Phase 4 | 2週間 | 2025-03-05 |
| Phase 5 | 4週間 | 2025-04-02 |

## リスクと対策

| リスク | 影響度 | 対策 |
| --- | --- | --- |
| Google API制限 | 高 | レート制限の監視とリトライロジック実装 |
| データ品質問題 | 中 | データ検証ロジックの強化 |
| LLM出力の不安定性 | 高 | QA Agentと再生成ループで対応 |
| 部門間の差異 | 中 | テンプレート機能で対応 |

