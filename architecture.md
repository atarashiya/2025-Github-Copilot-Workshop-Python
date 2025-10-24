# PomodoroタイマーWebアプリケーション アーキテクチャ案

## 1. 概要

本プロジェクトは、Flask（Python）とHTML/CSS/JavaScriptを用いたポモドーロタイマーWebアプリケーションです。UIは添付のモック画像を参考に設計します。

---

## 2. 技術構成

- **バックエンド**: Flask（API・セッション管理・タスク保存など）
- **フロントエンド**: HTML/CSS/JavaScript（UI・タイマー制御・ユーザー操作）
- **データ保存**: 必要に応じてSQLiteやファイル（ユーザーのタスク履歴等）

---

## 3. ディレクトリ構成例

```
project_root/
├── app.py                # Flaskアプリ本体
├── templates/
│   └── index.html        # メイン画面テンプレート
├── static/
│   ├── css/
│   │   └── style.css     # スタイル
│   └── js/
│       └── timer.js      # タイマー・UI制御
├── services/
│   └── timer_service.py  # タイマー管理ロジック
│   └── task_service.py   # タスク管理ロジック
├── models.py             # 必要ならDBモデル
├── tests/
│   └── test_timer_service.py
│   └── test_task_service.py
├── config.py             # 本番用設定
├── config_test.py        # テスト用設定
├── requirements.txt      # 依存パッケージ
└── README.md
```

---

## 4. バックエンド設計（Flask）

- **ルーティング例**
  - `/` : メイン画面（テンプレート表示）
  - `/api/start` : タイマー開始
  - `/api/stop` : タイマー停止
  - `/api/status` : タイマー状態取得
  - `/api/task` : タスク追加・履歴取得

- **セッション管理**
  - ユーザーごとにタイマー状態をセッションで管理

- **ビジネスロジック分離**
  - タイマー・タスク管理は `services/` ディレクトリに分離
  - Flaskルートはサービス層を呼び出すだけにする

- **データ保存**
  - タスク履歴やポモドーロ回数をDBやファイルで保存

---

## 5. フロントエンド設計（HTML/CSS/JavaScript）

- **UI構築**
  - タイマー表示、スタート/ストップ/リセットボタン
  - ポモドーロ回数や休憩表示
  - タスク入力欄・履歴表示

- **タイマー制御**
  - JavaScriptでタイマーを実装（setInterval等）
  - 状態変化時にAPIへ通知（fetch/Ajax）

- **レスポンシブデザイン**
  - CSSでスマホ・PC両対応

---

## 6. ユニットテスト容易性への配慮

- ロジックとルーティングの分離（services層）
- 依存性注入・モック化（DBや外部サービスは差し替え可能に）
- テスト用設定・DBの用意（config_test.py, SQLiteメモリDB等）
- 時間依存処理のテスト容易化（タイマーは関数化し、テスト時は時間をモック）
- テストフレームワーク導入（Pythonはpytest, JSはJest等）
- フロントエンドJSは関数化し、UI操作と分離

---

## 7. 拡張性・今後の展望

- ユーザー認証（Flask-Login等）
- タスク管理機能の追加
- ポモドーロ履歴のグラフ表示
- 通知機能（Web Notification API）

---

## 8. まとめ

- Flask＋HTML/CSS/JSのシンプルな構成
- ロジック分離・テスト容易性・拡張性を重視
- UI/UXはモック画像を参考に設計

今後の実装・運用にあたり、上記アーキテクチャをベースに進めてください。
