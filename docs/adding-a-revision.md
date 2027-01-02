# 新しい版を加えるとき

既にある法令リポジトリに、改正による新しい版（Revision）を加えるときの道案内です。作業の順に、確かめる文書を並べています。規則そのものはリンク先にあり、この文書では新しい規則を定めません。この文書とリンク先が食い違う場合は、リンク先に従ってください。参加する前に、[CONTRIBUTING.md](../CONTRIBUTING.md)を読んでください。

- 法令リポジトリがまだない場合は、[法令リポジトリを作るとき](creating-a-repository.md#リポジトリの作成)から始めます。最初の版は、起点のコミットに置きます。
- 従来の形式のままのリポジトリには、版を加える前に、[従来の形式の既存のリポジトリを移すとき](migrating-legacy-repositories.md#本文の作業を始める前に)の作業を済ませます。

## 1. 版を加える変更かを確かめる

版を加えるのは、新しい改正による状態を記録するときだけです。次の変更では、版を加えません。

| したいこと | 変更の種類 | 確かめる文書 |
|---|---|---|
| 転記の誤りを直す | `correction` | [変更の種類の宣言](committing-and-merging.md#変更の種類の宣言) |
| 官報正誤を反映する | `officialCorrection` | [変更の種類の宣言](committing-and-merging.md#変更の種類の宣言) |
| 記録済みの版の、欠けていた本文を補う | `restoration` | [変更の種類の宣言](committing-and-merging.md#変更の種類の宣言) |
| 版の取り違えを直す、版を撤回・統合・分割する | `revisionFix` | [変更の種類の宣言](committing-and-merging.md#変更の種類の宣言) |
| 記録済みの未施行の版の、施行日の確定を記録する | `metadata` | [未施行の法令がある場合の取り扱い](writing-data.md#未施行の法令がある場合の取り扱い) |

版を加える場合は、いくつ加えるかを決めます。版の単位は「一つの施行時点 × 一つの改正法令」なので、一つの改正法令でも、施行時点が分かれていれば版も分かれます（[REV-04](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/02-revision-ids.md#rev-04-版の粒度)）。

## 2. 作業ブランチを切る

最新の`main`から作業ブランチを切ります。ブランチ名の付け方は、[ブランチの取り扱い](committing-and-merging.md#ブランチの取り扱い)にあります。

## 3. 原典を集め、保存する

1. どの資料から本文を起こすかを、[原典資料](writing-data.md#原典資料)で確かめます。官報ではなく布告等の頒布で公布された改正は、[布告等の頒布で公布された法令](writing-data.md#布告等の頒布で公布された法令)によります。
2. 取得した画像等を、[追加の手順](source-artifacts.md#追加の手順)に従って`loj-artifacts`にPRで加えます。法令リポジトリにはコミットしません。
3. 取得したURL・取得日・ハッシュを控えます。[5. 版のデータを書く](#5-版のデータを書く)で`history.yaml`の`artifacts`に書きます。`loj-history/v1alpha1`で書いたリポジトリでは、`docs/sources/downloads.json`に書きます（[取得元の記録](source-artifacts.md#取得元の記録)）。

## 4. 改正法令を登録台帳に登録する

`history.yaml`の関係は、改正法令を登録台帳のRecordで指します。未登録を表す仮の値は書けません（[TYPE-01](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/05-types.md#type-01-recordref)）。改正法令のRecordがまだなければ、[登録台帳](https://github.com/law-of-japan/loj-registry)に`records/<Record ID>.yaml`を加えるPRを出します。

- Record IDの発行は[リポジトリの名称](creating-a-repository.md#リポジトリの名称)、Recordに書くことは[リポジトリの作成](creating-a-repository.md#リポジトリの作成)の1にあります。
- 関係の起点になるだけで本文を収録しない改正法令には、法令リポジトリを作らなくてかまいません（[リポジトリの作成](creating-a-repository.md#リポジトリの作成)の末尾）。
- 施行期日を別の政令や布告等で定めた場合は、その法令のRecordも要ります（[TIME-04](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/06-time.md#time-04-pendingと確定)）。

## 5. 版のデータを書く

書く前に、そのリポジトリの既存の版がどの組の`schemaVersion`で書かれているかを確かめ、同じ組で書きます（[規範仕様との関係](../CONTRIBUTING.md#規範仕様との関係)）。この文書の仕様へのリンクは、新しく書くデータの組13の版を指します。ほかの組で書くときは、その組の版の同じ番号の要件を確かめてください。

1. **revision_idを発行し、`versions/<revision_id>/`を作ります。** 発行の仕方と置くファイルは、[ファイル構成](creating-a-repository.md#ファイル構成)にあります。本文のない版（`text.status: absent`）には、このディレクトリを作りません。
2. **`law.yaml`と本文を書きます。** 書式は[各ファイルの内容と書式](writing-data.md#各ファイルの内容と書式)、字の選び方は[文字の扱い](writing-data.md#文字の扱い)にあります。改正法の附則は、版の本文に含めません。
3. **注記する字があれば、`glyphs.yaml`を書きます**（[文字の扱い](writing-data.md#文字の扱い)）。
4. **`history.yaml`に、新しい版と、その根拠になる関係・Sourceを加えます。**

   | 書くこと | 確かめる文書 |
   |---|---|
   | 改正の関係（`relations`）と、その内訳・施行時点 | [HIST-03](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-03-関係と内訳) |
   | 直前の版（`basedOn`） | [HIST-04](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-04-起点と基礎状態) |
   | どの関係で成立したか（`basis`） | [HIST-05](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-05-成立根拠) |
   | 施行時点（`effective`） | [HIST-06](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-06-版の時間の情報と順序)。未施行の改正は[未施行の法令がある場合の取り扱い](writing-data.md#未施行の法令がある場合の取り扱い) |
   | 経過措置等の適用の条件（`applicability`） | [HIST-07](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-07-適用関係) |
   | 本文の状態と、本文を起こした資料（`text`） | [HIST-08](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md#hist-08-本文の状態) |
   | 原典の画像等のハッシュと取得元（Sourceの`artifacts`） | [`artifacts`の書き方](source-artifacts.md#artifactsの書き方)。`loj-history/v1alpha1`で書いたリポジトリでは[`fixed`の書き方](source-artifacts.md#loj-historyv1alpha1の間のfixedの書き方) |

5. **照合記録を置く場合は、`collation.yaml`を書きます**（[照合記録](writing-data.md#照合記録)）。組13のリポジトリで使えます。
6. **README.mdを読み直します。** 題名を改める改正では、見出しも直します（[README.mdの更新](committing-and-merging.md#readmemdの更新)）。

## 6. コミットし、検査する

1. 版を加えるコミットに、`LoJ-Change: revisionAdd`と、加えた版の`LoJ-Revisions`を宣言します（[変更の種類の宣言](committing-and-merging.md#変更の種類の宣言)、[コミットメッセージ](committing-and-merging.md#コミットメッセージ)）。
2. 既存の版の項目や、`history.yaml`の収録範囲（`coverage`）・効力の終了（`termination`）も変えるときは、別のコミットに分けます。仕様から導いた案内で、`revisionAdd`のコミットではこれらを変えられないためです（[CHG-02](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/07-changes.md#chg-02-種類ごとの検査)）。
3. PRを出す前に、手元で[loj-validator](https://github.com/law-of-japan/loj-validator/blob/main/docs/next-spec-usage.md)を実行し、版の検査（L0・L1・L3）と変更検査に合格することを確かめます。

## 7. PRを出し、マージする

1. 法令リポジトリの`main`に向けてPRを出します。検証のワークフローが失敗したときは、[検証のワークフローと`.gitattributes`](creating-a-repository.md#検証のワークフローとgitattributes)で、検査の内容と、`main`が先に進んだ場合の直し方を確かめます。
2. 先に、手順3の`loj-artifacts`のPRと、手順4の登録台帳のPRをマージします。登録台帳を先にするのは仕様から導いた案内で、関係には発行済みのRecord IDしか書けないためです（[TYPE-01](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/05-types.md#type-01-recordref)）。画像等がすべての置き場所に揃うまで、法令リポジトリのPRはマージしません（[追加の手順](source-artifacts.md#追加の手順)の5）。
3. SquashマージかRebaseマージで統合します。種類の違うコミットを含むPRは、Rebaseマージにします（[ブランチの取り扱い](committing-and-merging.md#ブランチの取り扱い)）。
4. Squashマージでは、確定する前に見出しとtrailerを確かめます（[コミットメッセージ](committing-and-merging.md#コミットメッセージ)）。
