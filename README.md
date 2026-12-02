# APEXlang UI Patterns

Oracle APEX / APEXlang 向けの、画面デザインの型をまとめたスキルです。AI のコーディングエージェントに読み込ませて使います。

A design-pattern skill for Oracle APEX / APEXlang screens, meant to be loaded by AI coding agents. The documents are written in Japanese.

> 非公式のプロジェクトです。Oracle とは関係がありません。詳しくは [NOTICE](NOTICE) を見てください。

4つの見本の画面は、`index.html` で見比べられます。GitHub Pages では、このリポジトリのページの入口になります。

## 何ができるか

このスキルを読み込むと、AI が次のことを安定して行えるようになります。

- 「ミニマル」「ダークネオン」「稟議ルート」「スマホ現場」などの言葉から、合うデザインの型を選ぶ
- Universal Theme の CSS 変数と Template Options を優先した、アップグレードに強い直し方をとる
- 公式のスキルで作ったアプリに、あとからデザインの意図を当てる

## 公式のスキルとの関係

| 領域 | 担当 |
|------|------|
| APEXlang の構文、生成、検証、デプロイ | 公式の [oracle/skills](https://github.com/oracle/skills)（apex/apexlang） |
| 画面の見た目と UX の型、デザインの意図 | このスキル |

両方を一緒に使うことを勧めます。

## 対象

APEX 26.1 です。26.2 は確かめていません。実機で確かめていない点は、各型の文書に「未確認」として書いてあります。

## デザインの型

| 型 | 向いている画面 | ファイル |
|----|------|----------|
| ミニマル | 余白を大きくとる業務画面、Todo | `references/patterns/minimal.md` |
| ダークネオン | ダッシュボード、在庫、グラフの多い画面 | `references/patterns/dark-neon.md` |
| レビュー | 原票と確認欄を横に並べる画面 | `references/patterns/review-layout.md` |
| 3D | Three.js などの演出を置く画面 | `references/patterns/3d-scene.md` |
| RPG | マップやチャットのあるゲーム風の画面 | `references/patterns/rpg-style.md` |
| 稟議ルート | 申請と承認の流れを見せる画面 | `references/patterns/ringi-route.md` |
| 台帳グリッド | 一覧と詳細、密度の高い表 | `references/patterns/ledger-grid.md` |
| シフト盤 | 人×日付の勤務表、人数不足の表示 | `references/patterns/shift-board.md` |
| スマホ現場 | 訪問・点検など、片手で入れる画面 | `references/patterns/mobile-field.md` |

どの型にも共通する考え方は `references/principles.md` にあります。型ごとの見本の HTML は `examples/` にあります。

## 使い方

1. このリポを、使っているエージェントのスキルの置き場にコピーします
2. エージェントは `SKILL.md` の表を見て、要件に合う型の文書を読みます

## 試作アプリ

`applications/mobile-field/` に、スマホ現場の型で作った APEXlang のアプリがあります。APEX 26.1 と SQLcl 26.3 で取り込めることを確かめています。

1. 取り込み先のワークスペースの parsing schema で、`applications/mobile-field-setup.sql` を流します。アプリが読む表 `field_jobs` と、架空の見本のデータを作ります
2. `applications/mobile-field/deployments/default.json` の `__REQUIRED_WORKSPACE_NAME__` を、自分のワークスペース名に替えます
3. SQLcl でその parsing schema に接続し、次を流します。`-id` には、使っていないアプリの番号を入れます

```text
apex validate -input applications/mobile-field
apex import -input applications/mobile-field -id <アプリの番号>
```

`application.apx` の `checksumSalt` は公開用のダミー値です。自分の環境で使う時は、自分の値に替えてください。

## 検査

```bash
python3 scripts/check_repo.py
```

呼び出しの表、frontmatter、見本のパス、評価の JSON を確かめます。CSS 変数名も確かめたい時は、自分の APEX の Universal Theme の CSS から変数名の一覧を作り、`--ut-vars` で渡します。一覧はこのリポに入っていません。

```bash
python3 scripts/extract_ut_vars.py <Core.min.css> <テーマのスタイルの CSS> -o ut-vars.txt
python3 scripts/check_repo.py --ut-vars ut-vars.txt
```

CSS は、ファイルのパスか URL で渡します（APEX 26.1 の Universal Theme なら `.../themes/theme_42/26.1/css/Core.min.css` と、使うスタイルの `Vita.min.css` などです）。CSS で定義された名前と、`var(--名前, 既定値)` の形で読まれる名前を拾います。後者は、自分で値を入れて見た目を変えるための名前です。定義された名前だけにしたい時は `--declared-only` を付けます。

## ライセンス

- コード（`scripts/`、`index.html`、`examples/` の HTML・CSS・JavaScript、`applications/`）: MIT
- 文書（上に含まれないもの）: CC BY 4.0
- `applications/mobile-field/` のうち、公式の [oracle/skills](https://github.com/oracle/skills) の APEXlang の雛形から来たファイル: UPL 1.0（Copyright (c) 2025 Oracle and/or its affiliates）

詳しくは [LICENSE](LICENSE) を見てください。
