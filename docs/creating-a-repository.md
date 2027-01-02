# 法令リポジトリを作るとき

新しい法令を登録し、法令リポジトリを作るときに確かめてほしい規則です。参加する前に、[CONTRIBUTING.md](../CONTRIBUTING.md)を読んでください。従来の形式の既存のリポジトリについては、[従来の形式の既存のリポジトリを移すとき](migrating-legacy-repositories.md)を参照してください。

## リポジトリの名称

- 法令リポジトリは、一つのRecord（法令）につき一つです（HIST-01）。
- リポジトリの名称は、そのRecordのRecord IDと同じにします。仕様は、法令リポジトリの所在を登録台帳のRecordの`repository`で解決し、リポジトリの名称を参照の解決に使いません（RID-03）。このプロジェクトでは、Recordとリポジトリを見分けやすくするために、名称をRecord IDに揃えます。
- リポジトリを移転・改名したときは、登録台帳のRecordの`repository`を更新します（REG-02）。
- Record IDは、登録の管理主体が発行するランダムな文字列で、Crockford Base32の小文字（`0-9a-hjkmnp-tv-z`。`i`、`l`、`o`、`u`を除く）10文字です（RID-01、RID-02）。番号・日付・種別・題名からRecord IDを作ってはいけません。
- 発行するときは、登録台帳でこれまでに発行したすべてのID（撤回・統合・分割したIDと別名を含む）と、大小文字を区別せずに衝突しないことを確かめます（RID-01）。

以上に従えば、リポジトリの名称は以下の例のようになります。
> 3kq8vz0hmt

法令の題名と法令番号は、リポジトリのDescription、README.md、登録台帳のRecordの`label`で示します。リポジトリのDescriptionには、その法令の名称、通称、法令番号をコンマ&スペース区切りで列挙するものとします。これらは表示のためのものであり、参照の解決には使いません（RID-03）。

## リポジトリの作成

1. 登録台帳のリポジトリに、そのRecordのファイル`records/<Record ID>.yaml`を作り、`repository`に法令リポジトリの場所と正本ブランチ（`main`）を書きます（REG-01、REG-02）。番号主張や外部識別子は、原典で確かめた根拠と共に記録します（REG-03、REG-05）。
2. GitHubでRecord IDと同じ名称の空のリポジトリを作ります。README、.gitignore、ライセンスの自動生成はすべてオフにします。
3. ローカルの空のディレクトリでGit 2.28以降の `git init -b main` を実行し、最初の版までを起点のコミットに置きます。起点のコミットは、次のファイルを持ち、`LoJ-Change: revisionAdd`と、`LoJ-Revisions`に最初の版のrevision_idを宣言します。
   - [README.mdの書き方](#readmemdの書き方)に従った`README.md`
   - `history.yaml`の全体（最上位のフィールドと、最初の版のRevision、関係、Source）。それだけで仕様に適合する履歴マニフェストにします（`revisions`は一つ以上）。
   - 最初の版の版パッケージ（`versions/<revision_id>/`）。本文を収録する版（`text.status`が`complete`・`partial`）にだけ置きます。本文のない版（`origin: coverageStart`、`text.status: absent`等）には、版パッケージを置いてはいけません（HIST-08）。
   - [検証のワークフローと`.gitattributes`](#検証のワークフローとgitattributes)（`.gitignore`を含む）

   ```sh
   git add .
   git commit -m "祝日法の制定時の版を加える" -m "LoJ-Change: revisionAdd
   LoJ-Revisions: 7k2m9q4x"
   ```

   `history.yaml`の最上位のフィールド（`schemaVersion`、`record`、`coverage`、`termination`等）をファイルごと作れる`revisionAdd`は、最初のコミットだけです（CHG-02）。起点をREADMEだけにすると、後の`revisionAdd`では最上位のフィールドを作れず、最上位のフィールドだけを`metadata`で先に作ると、`revisions`が空の、仕様に適合しない記録版が`main`の履歴に残ります（HIST-02）。そのため、起点のコミットに最初の版までを置き、mainブランチのどのコミットの記録版も、それだけで検査できるようにします。
4. 起点はPRを通らず、CIも起点のコミットの変更検査を行いません（[検証のワークフローと`.gitattributes`](#検証のワークフローとgitattributes)）。pushする前に、ローカルで[loj-validator](https://github.com/law-of-japan/loj-validator/blob/main/docs/next-spec-usage.md)を実行し、L3と、`--base`を省いた変更検査（最初のコミットからの検査）に合格することを確かめてください。本文を収録する版がある場合は、L0・L1にも合格することを確かめます。本文のない版だけの起点では、L0・L1の対象がなく、検査器は終了コード3（合格した対象なし）を返します。
5. 組織のルールセットがある場合は、起点のpushを行える担当者を事前に確認します。作成したGitHubリポジトリを `origin` として登録し、`git push -u origin main` で起点のコミットを公開します。GitHubの既定のブランチが `main` であることを確認します。リポジトリで直接pushを制限するブランチ保護を設定する場合は、この時点で設定します。そこから作業ブランチを切ってください。以後の変更は[PRでマージします](committing-and-merging.md)。次の版を加える手順は、[新しい版を加えるとき](adding-a-revision.md)にあります。

本文を収録しない法令（改正法等）で、関係の起点になるだけのものは、登録台帳への登録だけでよく、法令リポジトリを作らなくてかまいません。

## ファイル構成

法令リポジトリは、次の構成とします（HIST-01）。

```text
<法令リポジトリ>/
  README.md                    # その法令の基礎情報（表示用）
  .gitattributes               # バイト列を保つための設定
  .gitignore                   # 手元の検査に使う資料をコミットしない設定
  .github/workflows/
    validate.yml               # 検証のワークフロー
  history.yaml                 # 履歴マニフェスト
  rebuild.yaml                 # 再構築報告（既存のリポジトリから移したRecordだけ）
  docs/sources/
    downloads.json             # 原典の画像等の取得元（loj-history/v1alpha1の場合。ほかは任意）
  versions/
    <revision_id>/             # 版（Revision）ごとのディレクトリ
      law.yaml                 # 版パッケージのManifest（loj/v1alpha4）
      main.md                  # 本則
      supplement.md            # 附則
      glyphs.yaml              # 字体注記（注記がある場合）
      collation.yaml           # 照合記録（置く場合）
```

- history.yaml
  - その法令の履歴（版の一覧、その法令を改正・廃止する関係、収録範囲、効力の終了）を記録するファイルです。
- versions/&lt;revision_id&gt;/
  - 一つの版（法令のある時点の状態）につき一つのディレクトリを作り、その版の本文を置きます。版のディレクトリは、history.yamlの版と一対一に対応させます。
  - revision_idは、版ごとにランダムに発行する、Crockford Base32の小文字8文字の識別子です（REV-01）。施行日や改正法の番号から作ってはいけません。ディレクトリ名はrevision_idとし、表示用のラベル（`label`）を直しても改名しません（REV-03）。
  - 版の単位は「一つの施行時点 × 一つの改正法令」です（REV-04）。
- law.yaml、本文のMarkdown
  - 版パッケージです。本文のファイルは`law.yaml`の`documents`に読み込む順に列挙します（MAN-01〜03）。
  - ファイルの分け方は任意ですが、本則を`main.md`に、附則を`supplement.md`（附則が複数ある場合はkeyごとのファイル）にまとめることを基本とします。従来の`chapterX.md`のような章ごとのファイル分割やディレクトリによる分類は、求めません。
- glyphs.yaml
  - 字体注記です。注記する字がある版にだけ置き、`law.yaml`の`documents`には列挙しません（GLYPH-01）。
- collation.yaml
  - 照合記録です。本文のある版に置くことを勧めます（COLL-01、[照合記録](writing-data.md#照合記録)）。`law.yaml`の`documents`には列挙しません。
- rebuild.yaml
  - 既存のリポジトリから原典による再構築で移したRecordにだけ置く、作業の記録です。
- README.md
  - 表示のための基礎情報です。README.mdの内容を、参照の解決や同一性の判断に使ってはいけません。書き方は[README.mdの書き方](#readmemdの書き方)を参照してください。
- docs/sources/downloads.json
  - 原典の画像等を取得したURL、取得日、SHA-256の記録です。`loj-history/v1alpha1`で書いた法令リポジトリで、画像等を取得した場合に置きます。`loj-history/v1alpha2`では`history.yaml`の`artifacts`に記録するので、置かなくてかまいません（[取得元の記録](source-artifacts.md#取得元の記録)）。正本のデータの外のファイルです（CHG-01）。新しい法令リポジトリでは、画像等そのものは`docs/sources/`にもコミットせず、共通アーカイブに置きます（[原典の画像等を保存するとき](source-artifacts.md)）。
- .gitattributes、.gitignore、.github/workflows/validate.yml
  - 正本のデータの外のファイルです（CHG-01）。置き方は、[検証のワークフローと`.gitattributes`](#検証のワークフローとgitattributes)を参照してください。

本文を収録していない法令で法令リポジトリを持つ場合は、`history.yaml`だけを置き、`versions/`を置かなくてかまいません（HIST-01）。

完全な例として、[国旗及び国歌に関する法律の法令リポジトリ](https://github.com/law-of-japan/9j331epxx7)を参照してください。既存のリポジトリから移した例は、仕様の適合ケースの正例（[rebuild-001](https://github.com/law-of-japan/loj-spec/tree/main/conformance/loj-rebuild/v1alpha2/valid/rebuild-001/repo)、国民の祝日に関する法律）にあります。この例は組3で書かれているので、`rebuild.yaml`のほかのファイルは、[各ファイルの内容と書式](writing-data.md#各ファイルの内容と書式)の表の版で書いてください。

各ファイルの書き方は、[本文・データを書くとき](writing-data.md)を参照してください。

## README.mdの書き方

README.mdは、法令リポジトリを開いた人に、その法令が何で、記録がどこにあるかを案内するためのものです。正本のデータの外のファイルで（CHG-01）、検査器はREADME.mdを検査しません。そのため、README.mdと`history.yaml`の内容が食い違っても、CIでは見つかりません。

食い違いを防ぐため、README.mdには、版を加えても変わらないことだけを書き、`history.yaml`に記録する値は写さずに、`history.yaml`や閲覧サイトへのリンクで案内します。

### 書くこと

次の雛形に従って書きます。文はです・ます体で書きます。山括弧（`<…>`）の部分を置き換え、当てはまらない行と節は削ります。

```markdown
# <法令の題名>

<法令番号>（Record ID: `<Record ID>`）。正本ブランチは`main`です。

- [履歴](history.yaml): この法令の記録の本体
<!-- 次の行は、loj-siteのconfig.jsonのlawsに載せた法令にだけ置く -->
- [閲覧サイト](https://law-of-japan.org/laws/<Record ID>/): 条文を読むためのページ（正本ではありません）
- [登録台帳](https://github.com/law-of-japan/loj-registry/blob/main/records/<Record ID>.yaml): この法令と、関係する法令のRecord

この法令の版を記録版まで固定して引用するときは、固定参照`loj:law-of-japan/<Record ID>/<revision_id>@<commit>`を使ってください。`<commit>`は、mainブランチから到達できるコミットの完全なハッシュです。

## 旧履歴

このリポジトリは、従来の形式の記録を原典から作り直したものです。従来の形式の次のブランチは、凍結して残しています。

- `master`
- `<旧ブランチ>`

旧コミットとこの記録の版との対応は、[再構築報告](rebuild.yaml)の`mappings`にあります。

## 作業の記録

- [<記録の名前>](docs/<ファイル>.md)
```

- 見出しは、法令の題名を原典の字のまま書きます（[文字保存方針](../CONTRIBUTING.md#文字保存方針)）。題名は`history.yaml`等の値の写しですが、リポジトリを開いた人がどの法令かを知るのに欠かせず、変わるのは題名を改める改正の版を加えるときに限られるので、例外として書きます。題名を改める改正の版を加えるときは、見出しも直します（[README.mdの更新](committing-and-merging.md#readmemdの更新)）。
- 法令番号は、[法令番号の漢数字での表記](committing-and-merging.md#法令番号の漢数字での表記)に従って書きます。
- 閲覧サイトの行は、[loj-site](https://github.com/law-of-japan/loj-site)の`config.json`の`laws`に載せた法令にだけ置きます。loj-siteに法令を載せたときは、そのPRと合わせて、法令リポジトリのREADME.mdに行を加えるPRを出します。
- 固定参照の文は、版（revision_id）とコミットの両方で指す形にします。コミットだけでは対象の版が定まらず（FIXREF-03）、GitHub等のURLは参照そのものではないためです（FIXREF-02）。書き方は[参照の書き方](writing-data.md#参照の書き方)にあります。`law-of-japan`は、登録台帳の`space.yaml`の`id`（登録空間）です。
- 登録台帳の行は、Record IDで登録台帳のRecordを指します。題名やリポジトリの名称で法令を指しません（RID-03）。
- 「旧履歴」の節は、従来の形式の既存のリポジトリから移したRecordにだけ置きます。凍結した旧ブランチは、旧`master`以外のもの（例: `19500502_131`）も含めて、一つずつ箇条書きにしてすべて書きます（[既存のリポジトリの`master`ブランチ](migrating-legacy-repositories.md#既存のリポジトリのmasterブランチ)、REB-08）。
- 「作業の記録」の節は、`docs/`の下に移行の記録等の文書を置いた場合にだけ置きます。原典の取得元（`docs/sources/downloads.json`）もここに並べてかまいません。

### 書かないこと

次の値は`history.yaml`に記録するもので、版を加えるたびや確認を進めるたびに変わります。README.mdには写さず、`history.yaml`や閲覧サイトで見てもらいます。

- 収録している版の一覧、各版のrevision_id・施行日・原典・改正の内容
- 「最新の版」「現行の版」の表示、「制定時の版を収録する」「〇年の改正までを収録する」等の収録の範囲
- 確認の状態（`glyphCheck`、`coverage`、`correctionsSurveyed`、`applicability`等）と、未確認・未調査であることの説明
- 字体注記の数や`basis`の内訳

収録の範囲や確認の状態について補足が要る場合（例: 本法の改正ではない特例を収録しない理由）は、`docs/`の下の文書に書き、「作業の記録」の節からリンクします。その文書には、書いた日付と、その時点の記録版（コミット）を書いてください。後で記録が変わっても、どの時点の説明かが分かるようにするためです。

検証のワークフローの説明や更新の手順は、README.mdに書きません。[検証のワークフローと`.gitattributes`](#検証のワークフローとgitattributes)にあります。

## 検証のワークフローと`.gitattributes`

法令リポジトリには、検証のワークフロー（`.github/workflows/validate.yml`）と`.gitattributes`を置きます。ワークフローがないと、PRで検査器が動かず、仕様に適合しないデータや変更の種類の宣言の誤りを、マージする前に見つけられません。

- `validate.yml`は、[loj-validator](https://github.com/law-of-japan/loj-validator)の再利用ワークフロー`validate-law.yml`を呼びます。
  - `uses`の`@`の後と`validator-ref`には、loj-validatorの同じコミットの完全なSHA（40桁）を書きます。ブランチ名、タグ、短いSHAは使いません。検査器が変わると結果が変わるため、どの検査器で検査したかを固定するためです。二つのSHAが食い違っても自動では検出されないので、更新するときは両方を同時に書き換えます。
  - `change-base`には、PRではbaseのコミット、`main`へのpushでは直前の`main`のコミットのSHAを渡します。これで、変更検査（CHG-01〜03）がPRとmainブランチの各コミットを検査します。Squashマージで確定したコミットメッセージは、PRの時点では検査できないため、`main`へのpushでも検査します。
  - この見本は、作業ブランチが最新の`main`から切られていることを前提にします。作業ブランチを切った後に別のPRが`main`に入ると、PRのbaseのコミットが作業ブランチの祖先でなくなり、変更検査が設定の誤りで失敗します（`change-base`は検査するコミットの祖先でなければなりません）。そのときは、作業ブランチを最新の`main`にrebaseしてpushし直し、検査をやり直してください。作業ブランチへのforce pushはかまいません（force pushを禁じているのはmainブランチです）。
  - 見本は、loj-validatorのリリースのバイナリを使います。`validator-version`には版を、`validator-sha256`にはリリースの`SHA256SUMS`にあるLinux x86_64のバイナリの値を書き、二つのSHAには、その版のタグが指すコミットを書きます。版を上げるときは、四つの値を同時に書き換えます。版とコミット、ハッシュが食い違うと、設定の誤りとしてジョブが失敗します。
  - 検査の対象がないこと（`rebuild.yaml`を置かない新しい法令リポジトリの再構築報告の検査、本文のない版だけの法令リポジトリのL0・L1の検査）は、ジョブの失敗になりません。artifactの`summary.json`に`notApplicable`と記録されます。
  - 入力と検査の細部は、loj-validatorの[法令リポジトリの共通CI](https://github.com/law-of-japan/loj-validator/blob/main/docs/reusable-workflow.md)を参照してください。
- `.gitattributes`は、YAMLのファイル、`versions/`の下のファイル、原典の画像等（既存のリポジトリで`docs/sources/`に置いている場合）を改行の変換から外し、Markdown、Python、JSONのファイルの改行をLFに揃えます（`versions/`の下のMarkdownも、後の行が優先されるためLFに揃います）。Windows等で取り出してコミットしても、記録したバイト列が変わらないようにするためです（[文字保存方針](../CONTRIBUTING.md#文字保存方針)）。
- `.gitignore`は、手元の検査のために原典の画像等を写す`artifacts/`を、コミットしないようにします（[ハッシュでの引き方](source-artifacts.md#ハッシュでの引き方)）。画像等は法令リポジトリに置かないためです。
- ワークフロー、`.gitattributes`、`.gitignore`は、[起点のコミット](#リポジトリの作成)に、最初の版と一緒に置きます。ワークフローは、`history.yaml`のないリポジトリを検査できません。
- 後でこれらのファイルだけを加える、または更新するコミットは、`LoJ-Change: auxiliary`と宣言します（[変更の種類の宣言](committing-and-merging.md#変更の種類の宣言)）。

見本は次のとおりです（[18960427-law-89](https://github.com/law-of-japan/18960427-law-89)の設定を、loj-validator 0.2.2のリリースのバイナリを使う形に改めたもの）。新しく置くときは、検査器の四つの値を、その時点で使うリリースのものに置き換えてください。

```yaml
# .github/workflows/validate.yml
name: Validate
on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
jobs:
  law:
    uses: law-of-japan/loj-validator/.github/workflows/validate-law.yml@c25847988837ef33196aee1af1cfb8d6d9cbf84b
    with:
      validator-ref: c25847988837ef33196aee1af1cfb8d6d9cbf84b
      validator-version: 0.2.2
      validator-sha256: b19bdad9827d1a2b312736b3326829ed69a54757f2f31e8e8f520e28d1b08208
      change-base: ${{ github.event.pull_request.base.sha || (!github.event.created && github.event.before) || '' }}
```

```text
# .gitattributes
# Preserve recorded source bytes across Windows and other checkouts.
versions/** -text
*.yaml -text
*.md text eol=lf
*.py text eol=lf
*.json text eol=lf
docs/sources/** -text
```

`.gitignore`は、上の見本のリポジトリにはまだないので、新しく置くときは次のとおりとします。

```text
# .gitignore
# Local copies of source artifacts for offline checks; they live in loj-artifacts.
/artifacts/
```

`change-base`の式は、ブランチを作ったpush（起点のコミットを公開するpushを含みます）と手動の実行では空になり、そのときは変更検査を行いません。起点のコミットの変更検査は、pushする前にローカルで行います（[リポジトリの作成](#リポジトリの作成)の4）。

従来の形式の既存のリポジトリから移し、旧コミットの上に`main`を始めたリポジトリでは、`change-base`と`legacy-boundary`に旧履歴の境界を書きます（[`main`の始め方](migrating-legacy-repositories.md#mainの始め方)）。
