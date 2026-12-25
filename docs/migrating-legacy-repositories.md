# 従来の形式の既存のリポジトリを移すとき

従来の形式（このガイドラインの以前の版に従ったもの）の既存の法令リポジトリを、原典から作り直して新しい形式へ移すときに確かめてほしい規則です。参加する前に、[CONTRIBUTING.md](../CONTRIBUTING.md)を読んでください。

移行の手順は、[旧リポジトリから原典による再構築への移行の手順](https://github.com/law-of-japan/loj-spec/blob/main/docs/migration-from-legacy.md)を参照してください。既存の法令リポジトリの移行は、仕様の検査器ができてから始めます。検査器がないと、移したデータが仕様に適合することを確かめられないためです。

移した後の法令リポジトリのファイル構成と書き方は、新しく登録する法令と同じです（[法令リポジトリを作るとき](creating-a-repository.md#ファイル構成)、[本文・データを書くとき](writing-data.md)、[コミットし、マージするとき](committing-and-merging.md)）。ここには、既存のリポジトリに特有のことだけを書きます。

## 本文の作業を始める前に

旧リポジトリで本文の作業を始めるときは、次の1〜4をこの順に進めます。1・2は`main`の起点のコミットを作る前に、3は版を加える最初のPRを開く前に済ませ、4はPRを開くたびに確かめます。順序を誤ると、PRのマージ先が凍結した旧`master`になったり（REB-08の違反）、登録台帳にRecordがないまま正本ができたり（REG-01、REG-02の違反）します。作業全体の順序は、仕様の手順の[作業の順序](https://github.com/law-of-japan/loj-spec/blob/main/docs/migration-from-legacy.md#作業の順序)も参照してください。

1. **旧リポジトリを凍結する。** 旧`master`（旧来の規定のブランチ）と、それ以外の旧ブランチ（例: `19500502_131`、`not_entered_into_force`）をすべて凍結します。凍結は、GitHubのブランチ保護またはルールセットで、そのブランチへのpush・force push・削除を禁じて行います。旧来の規定のブランチの、凍結した時点のコミットの完全なハッシュ（40桁）を控えます。これを、再構築報告（`rebuild.yaml`）の`legacy.frozenAt`に書きます（[既存のリポジトリの`master`ブランチ](#既存のリポジトリのmasterブランチ)）。
2. **登録台帳にRecordを登録する。** 登録台帳のリポジトリに`records/<Record ID>.yaml`を作るPRを出し、マージします。`repository`には、法令リポジトリの`location`と`canonicalBranch: main`を書きます。それより前の名称は`aliases`に記録します（REG-01、REG-02、[既存のリポジトリの名称](#既存のリポジトリの名称)）。
3. **`main`を作り、規定のブランチを`main`に切り替える。** [`main`の始め方](#mainの始め方)に従って起点のコミットを`main`として公開し、GitHubのリポジトリの設定で、規定のブランチを`main`に切り替えます。
4. **作業ブランチを`main`から切り、PRのマージ先を`main`にする。** 規定のブランチを切り替える前に作ったブランチやPRは、マージ先が旧`master`のままになっていることがあります。PRを開くときは、マージ先（base）が`main`であることを確かめます。マージ先が旧`master`のPRは、PRの画面の「Edit」でbaseを`main`に付け替え、作業のコミットだけを`main`の上に移してpushし直します。`main`は親のないコミットから始めるので、旧`master`の上に作った作業ブランチを単に`main`へrebaseすると、旧履歴のコミットまで持ち込みます。`git rebase --onto main <作業ブランチを切った旧コミット> <作業ブランチ>`のように、移す範囲を指定してください（旧`master`以外の旧ブランチから切った場合も、切ったコミットを指定します）。

旧来の規定のブランチが`main`の場合は、2の`canonicalBranch`と3・4を、このとおりには進められません。[`main`の始め方](#mainの始め方)の見本の後の注意に従ってください。

## 既存のリポジトリの名称

- 既存の法令リポジトリの名称は、凍結した後も変えません。旧リポジトリの名称を含むURL（`blob/master/…`等）による既存のリンクを保つためです（REB-08）。GitHubの改名の転送には頼りません。
- 既存の名称（`law.yaml`がある場合は`law.id`）を、そのままRecord IDとします（REB-02）。
- 既存の名称が日付や種別を含んでいても、Record IDから日付・種別を読み取ってはいけません（REB-02、MAN-01）。
- それより前に使っていた名称は、登録台帳のRecordの`aliases`に記録します。

参考として、既存のリポジトリの名称は以下の旧規則で付けられています。この規則で新しい名称を付けることはしません。

- 「YYYYMMDD-種別-番号」の形式で、YYYYMMDDは公布の日付、番号は法令番号等です。憲法のように法令番号がない場合は、YYYYMMDD-constitutionのように番号を書きません。
- 種別は、憲法がconstitution、法律がact、勅令がimperialOrder、政令がcabinetOrder、府省令がministerialOrdinance、規則がruleです。
- 府省令、規則等が細分される場合は「日付-種別-府省名等-番号」とし、府省名等のキーは、発令機関の一覧の各機関に該当するかどうかをビット列にし、36進数で表したものです（例: 19470830-ministerialOrdinance-B8JK-23）。キーを作るスクリプトと機関の一覧は、もう使わないため削除しました。発令機関は、登録台帳のRecordに原記載のまま記録します。

## 既存のリポジトリの`master`ブランチ

- 従来の形式の既存のリポジトリでは、規定のブランチ（`master`、または`main`）を、移行を始める時点で凍結します。凍結した旧履歴に、push・force pushしてはいけません（REB-08）。
- `blob/master/…`等の既存のリンクを壊さないように、旧`master`は残し、新しい正本は`main`ブランチに置きます。旧`master`が規定のブランチであれば、`main`を新しく作り、規定のブランチを`main`に切り替えます。
- 従来の`not_entered_into_force`ブランチ等、旧`master`以外の既存のブランチも、同様に凍結して残します。
- 再構築報告（`rebuild.yaml`）の`mappings`が、旧`master`以外の旧ブランチ（例: `19500502_131`）のコミットを指すときは、そのブランチを必ず凍結して残し、法令リポジトリの`README.md`で、そのブランチの名称と所在を案内します。そのコミットは旧`master`から到達できないことがあり、ブランチを消すと到達できなくなるためです（REB-08）。

### `main`の始め方

- `main`は、親のないコミットから始めます。旧コミットには、残した旧`master`から到達できます（REB-08）。起点のコミットは、新しい法令リポジトリと同じく作り（[リポジトリの作成](creating-a-repository.md#リポジトリの作成)の3、4）、次のファイルを置いて、`LoJ-Change: revisionAdd`と`LoJ-Revisions`を宣言します。
  - `README.md`と、`history.yaml`の全体。`README.md`は[README.mdの書き方](creating-a-repository.md#readmemdの書き方)に従い、「旧履歴」の節に、凍結した旧ブランチをすべて書きます。従来の形式の`README.md`（目次や本文へのリンク）は引き継ぎません。
  - 最初の版の版パッケージ（`versions/<revision_id>/`）。本文を収録する版（`text.status`が`complete`・`partial`）にだけ置きます。先行する版があることは確かめられても原典から本文を起こせない場合等に、本文のない版（`text.status: absent`）を記録したときは、その版には版パッケージを置いてはいけません（HIST-08）。
  - 再構築報告（`rebuild.yaml`）の全体
  - 検証のワークフローと`.gitattributes`
- 次の見本は、旧リポジトリに`main`ブランチがない場合（旧来の規定のブランチが`master`の場合）のものです。旧来の規定のブランチが`main`であれば、その`main`も凍結の対象なので、`git switch --orphan main`は同じ名前のブランチがあるため失敗し、`origin/main`へのpushも凍結した履歴への非fast-forwardのpushになります。この場合は、見本のまま進めず、旧来のリンクを保てる正本の公開先（ブランチ名、登録台帳のRecordの`repository`に書く正本ブランチ）を、このガイドラインのリポジトリのissueで決めてから進めてください。

  ```sh
  git switch --orphan main
  # 旧masterのファイルは作業ツリーから消えるので、README.md等を新しく作る
  git add .
  git commit -m "祝日法の制定時の版を再構築する" -m "LoJ-Change: revisionAdd
  LoJ-Revisions: 7k2m9q4x"
  # pushする前に、ローカルで検査器を実行し、すべてに合格することを確かめる
  git push -u origin main
  ```

- 起点はPRを通らず、`main`を作るpushではCIが変更検査を行いません。`git commit`と`git push`の間に、ローカルで[loj-validator](https://github.com/law-of-japan/loj-validator/blob/main/docs/next-spec-usage.md)を実行し、L3、`--base`を省いた変更検査（最初のコミットからの検査）、再構築報告の検査（`--check rebuild`）に合格することを確かめてください。本文を収録する版がある場合は、L0・L1にも合格することを確かめます。本文のない版だけの起点では、L0・L1の対象がなく、検査器は終了コード3（合格した対象なし）を返します。CIでは、対象がないことはジョブの失敗になりません（[検証のワークフローと`.gitattributes`](creating-a-repository.md#検証のワークフローとgitattributes)）。例えば、`rebuild.yaml`の`mappings`が`history.yaml`にないRevisionを指していると、公開した後に再構築報告の検査で失敗します。
- 旧コミットの上に`main`を始めることもできますが、その場合は、変更検査に旧履歴の境界（`main`の最初のコミットの親）を毎回与える必要があります（CHG-03）。境界は、ファイルやコミットメッセージから推定されません。境界を与えずに検査すると、baseを与えなければ旧コミットが宣言のないコミットとして不合格になり（CHG-03）、旧コミットをbaseに与えても`main`の最初のコミットが範囲の外の変更として不合格になります（CHG-02）。追加の設定が要らないように、これから移すリポジトリでは親のないコミットから始めてください。
- 既に旧コミットの上に`main`を始めて公開したリポジトリでは、`main`を作り直しません。作り直すには、mainブランチにforce pushすることになるためです（[ブランチの取り扱い](committing-and-merging.md#ブランチの取り扱い)）。

旧コミットの上に`main`を始めたリポジトリでは、[検証のワークフロー](creating-a-repository.md#検証のワークフローとgitattributes)の`legacy-boundary`に旧履歴の境界の完全なSHAを書き、`change-base`にも同じSHAを書きます。PRでも`main`へのpushでも手動の実行でも、`main`の最初のコミットから検査するためです（`legacy-boundary`は、`change-base`と一緒にしか与えられません）。次は、[19500502-law-131](https://github.com/law-of-japan/19500502-law-131)の設定を、loj-validator 0.2.0のリリースのバイナリを使う形に改めたものです。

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
    uses: law-of-japan/loj-validator/.github/workflows/validate-law.yml@9a2a1e5a7b8e507173bb2e42c0540b097d223e38
    with:
      validator-ref: 9a2a1e5a7b8e507173bb2e42c0540b097d223e38
      validator-version: 0.2.0
      validator-sha256: c85491a00de1fff694f30b8fdbc396aa12f48d7e0ccc8cc2d853c9acd5299754
      # Validate every canonical commit, including on manual runs and initial pushes.
      change-base: 3fcc2b5caf59801f6e64e0355f3c038f5e3989ef
      legacy-boundary: 3fcc2b5caf59801f6e64e0355f3c038f5e3989ef
```

境界は、`main`の正本を始めたコミットの親です。正本を始めたコミットは、移行のPRや当時の作業の記録で特定し、そのコミットを`<最初のコミット>`として、`git rev-parse <最初のコミット>^`で親の完全なSHAを確かめます。`LoJ-Change`のtrailerの有無から、正本を始めたコミットを決めてはいけません。正本を始めたコミットに宣言を書き漏らしていると、そのコミットが旧履歴に入り、宣言漏れ（CHG-03の違反）が検査されなくなるためです。境界の根拠は、仕様の[DDR-031](https://github.com/law-of-japan/loj-spec/blob/main/docs/design-decisions/031-legacy-boundary.md)を参照してください。

## 旧本文を下書きにするとき

従来の形式の既存のリポジトリの本文（旧本文）も、下書きとしてだけ使えます。旧本文を版の本文の根拠にはせず、`text.sources`にも挙げません（REB-03）。旧本文を下書きにした版は、e-Govの本文を下書きにする場合と同じく、版ごとに原典資料と字ごとに照合して直し、照合したかどうかを`text.glyphCheck`に記録します。旧本文と原典の差は、再構築報告（rebuild.yaml）の`differences`に記録します（REBR-05）。改正後の版は、旧本文の改正後の全文から起こさず、基礎の版に改正の原典を当てはめて作ります（REB-03、REB-05）。

原典資料の選び方は、[原典資料](writing-data.md#原典資料)を参照してください。

## 従来のリンク

- 既存のリポジトリの旧コミットへのリンクや`blob/master/…`へのリンクは、固定参照ではありません（REB-08）。凍結して到達できるように残しますが、新しい記録版と同じものとして案内しないでください。
- 旧コミットに対応する版を案内するときは、再構築報告（rebuild.yaml）の旧コミットと版の対応を使って、Revision参照として案内します（REB-08）。

参照の形式は、[参照の書き方](writing-data.md#参照の書き方)を参照してください。
