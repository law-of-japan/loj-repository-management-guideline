# 本文・データを書くとき

本文、`law.yaml`、`history.yaml`、`glyphs.yaml`等を書くときに確かめてほしい規則です。参加する前に、[CONTRIBUTING.md](../CONTRIBUTING.md)を読んでください。ファイルの置き場所は、[法令リポジトリを作るとき](creating-a-repository.md#ファイル構成)を参照してください。

拡大や見比べ方のコツ、照合する字の選び方、気をつけたい組版は、規則とは別に[原典を写すときの参考](transcription-tips.md)にまとめています。

## 各ファイルの内容と書式

各ファイルは、それぞれのschemaVersionの仕様に従って書いてください。

| ファイル | schemaVersion | 仕様 |
|---|---|---|
| `law.yaml`と本文のMarkdown | `loj/v1alpha4` | [loj/v1alpha4](https://github.com/law-of-japan/loj-spec/blob/main/spec/v1alpha4/01-overview.md) |
| `history.yaml` | `loj-history/v1alpha2` | [loj-history/v1alpha2](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-history/v1alpha2/01-history.md) |
| `glyphs.yaml` | `loj-glyphs/v1alpha3` | [loj-glyphs/v1alpha3](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-glyphs/v1alpha3/01-glyphs.md) |
| `collation.yaml` | `loj-collation/v1alpha1` | [loj-collation/v1alpha1](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-collation/v1alpha1/01-collation.md) |
| `rebuild.yaml` | `loj-rebuild/v1alpha2` | [loj-rebuild/v1alpha2](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-rebuild/v1alpha2/01-rebuild.md) |

官報ではなく布告等の頒布で公布された法令（[下の節](#布告等の頒布で公布された法令)）は、`glyphs.yaml`を置かない場合も、`loj-glyphs/v1alpha2`以降を含む組（[組み合わせて使える版](https://github.com/law-of-japan/loj-spec/blob/main/spec/README.md#組み合わせて使える版)。上の表の組13はこれに当たります）で書きます。`loj-glyphs/v1alpha1`のGLYPH-07は字体の根拠を官報に限り、配布本と『法令全書』等の底本を記録する方法を持たないためです。既に書いたリポジトリでは、`loj/v1alpha4`の組11、`loj/v1alpha3`の組5、`loj/v1alpha2`の組4もこれに当たります。

組13で書いた例は、[国旗及び国歌に関する法律の法令リポジトリ](https://github.com/law-of-japan/9j331epxx7)を参照してください。再構築報告を含む構成は、[法令リポジトリ全体の例](https://github.com/law-of-japan/loj-spec/tree/main/conformance/loj-rebuild/v1alpha2/valid/rebuild-001/repo)で確認できます。後の例は組3で書かれているので、再構築報告のほかのファイルは、上の表の版で書いてください。

本文のMarkdownについて、注意すべきことは以下です。詳細と、以下にない事項は仕様に従ってください。

- 本文は、原典資料から起こします（[原典資料](#原典資料)）。字体の根拠は、公布された本文（官報と官報正誤。布告等の頒布で公布された法令では配布本）です（GLYPH-07）。[文字保存方針](../CONTRIBUTING.md#文字保存方針)に従い、旧字体や踊り字も原典どおりとします。
- すべてのファイルは改行で終了する（BASIC-02）。
- 編・章・節・款・目・条は、Headingを用いて「第一章　総則」「第一条（目的）」のように原文のラベルで記述する（HEAD-01）。Headingのレベルは表示上の深さであり、所属は見出しのラベルで決まります。
- 項・号・細分は、Ordered listやUnordered listではなく、HTMLコメントのマーカー（`<!-- loj:paragraph number=1 -->`等）で記述する（DIR-01）。
- 無番号の項、表、前文、制定文は、それぞれの構造（PARA-01、TABLE-01〜03、PRE-01〜02）で記述する。表を箇条書きで書くことはしません（BASIC-03）。
- 公布文、御名御璽、署名は、版の本文に含めない（BASIC-03）。
- 改正法の附則は、被改正法令の版に含めない。被改正法令の版には、その法令自身の本則と附則（改正で加えられた部分を含む）だけを記述する（BASIC-03）。改正法の附則のうち施行期日や経過措置は、history.yamlの関係の根拠として参照します（HIST-03）。
- 仕様で表現できない構造を含む場合は、`law.yaml`の`unsupportedFeatures`に記録する（BASIC-03）。

## 原典資料

版の本文は、公布された本文（官報と官報正誤）から起こします（GLYPH-07）。官報への掲載で公布された法令の原典資料は、以下の優先順位をもって選択するものとします。布告等の頒布で公布された法令は、[布告等の頒布で公布された法令](#布告等の頒布で公布された法令)によります。

1. 官報と官報正誤
2. 御署名原本（[国立公文書館_デジタルアーカイブ](https://www.digital.archives.go.jp)）。官報を入手できない場合に限ります。この場合は、history.yamlの`text.glyphCheck`を`unverified`とし、官報を入手した時点で照合します（REB-05）。

[衆議院_制定法律](https://www.shugiin.go.jp/Internet/itdb_housei.nsf/html/housei/menu.htm)のページやe-Govの本文は、作業の手がかりとして使えますが、版の本文や字体の根拠にはしません。衆議院_制定法律ページにはOCRの都合による誤字があり、e-Govの本文は新字体に置き換えられているためです。官報への掲載で公布された改正で、官報も御署名原本も入手できない版は、本文のない版（`text.status: absent`）として記録します（REB-05）。

国立国会図書館デジタルコレクションの官報画像を使うときは、転記前に書誌の注記（IIIFマニフェストの書誌情報を含む）を確認します。「原本汚損」「非可読」等の記載があれば、指定されたコマ・頁・段を画像で開き、収録する本文のどの字に当たるかを照合してください。

- 同じ号の官報の別の複製で読めた場合は、その字を官報の字として転記します。その字に `illegible` は付けません。読めた複製は `history.yaml` に別のSource（`kind: promulgation`）として登録し、`title` に官報の号と複製を識別できる所蔵・撮影情報を書きます。その版の `text.sources` からもこのSourceを指します。
- 官報で読めない場合は、入手できる御署名原本等の該当箇所を確かめます。その資料で読めた字を採用するときは、見えている部分とも合うことを確かめ、その資料を `history.yaml` の別のSourceとして登録します。`glyphs.yaml` に `illegible`、`basis: otherSource` として、`evidence` から、官報で読めない箇所と、ほかの原典で読めた箇所をそれぞれのSourceで指します。
- 字を決められない場合は本文に〓（U+3013）を置き、`glyphs.yaml` に `illegible` として該当箇所と根拠を記録します。官報で見えている部分とほかの原典の字が合わない場合や、原典の間で字が食い違う場合は、官報正誤を確認します。正誤があればその訂正を反映し、見つからなければ〓の注記に加えて、その版の `text.variances` に食い違いを `verification: disputed` として記録します。詳しくは[字体注記仕様のGLYPH-02・05・06・07](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-glyphs/v1alpha3/01-glyphs.md)を参照してください。

原典資料の画像等の保存先と、`history.yaml`のSourceの`artifacts`の書き方は、[原典の画像等を保存するとき](source-artifacts.md)を参照してください。画像等は法令リポジトリにコミットせず、ハッシュと取得元を記録します。

従来の形式の既存のリポジトリの本文（旧本文）を下書きにするときは、[旧本文を下書きにするとき](migrating-legacy-repositories.md#旧本文を下書きにするとき)を参照してください。

それぞれのシステムに全文が記載されているかどうかは、[日本法令索引](https://hourei.ndl.go.jp/)を用いて確認することができる。

### 布告等の頒布で公布された法令

官報の創刊（明治16年7月）より前の法令の多くは、官報への掲載ではなく、布告等の配布本の頒布で公布されました。このような法令では、政府が公布時に発行・頒布した配布本が公布された本文です。布告等が別冊を本文として指定する場合は、その別冊も含みます（GLYPH-07）。官報の創刊日は個々の法令の公布方法を示さないので、公布方法は法令ごとに確かめます（[DDR-021](https://github.com/law-of-japan/loj-spec/blob/main/docs/design-decisions/021-glyph-notes.md#布告の頒布で公布された法令v1alpha2)）。仕様の規則は、[loj-glyphs/v1alpha3のGLYPH-07](https://github.com/law-of-japan/loj-spec/blob/main/spec/loj-glyphs/v1alpha3/01-glyphs.md#glyph-07-字体の根拠とする資料)を参照してください。

原典資料は、次の順に選びます。

1. 配布本（布告文と別冊）。所蔵の違う紙、別の撮影の画像等、同じ印行の複製で読めた字は、配布本の字として扱います（GLYPH-07）。
2. 配布本を確認できない箇所は、『法令全書』を底本として本文を起こしてかまいません。本文のない版（`text.status: absent`）にはしません。配布本を探した範囲（所蔵先、目録、デジタルアーカイブ等）は、[起こし方の記録](#起こし方の記録)に書きます。

#### 『法令全書』を底本にした版の記録

『法令全書』を底本にした版は、次のように記録します。

- 底本を`history.yaml`のSource（`kind: other`）として登録します。`title`に書名・巻と、所蔵・資料IDを書きます（例: `法令全書 明治十三年（国立国会図書館デジタルコレクション 資料ID 787960）`）。`uri`には資料の閲覧ページ（`https://dl.ndl.go.jp/pid/<資料ID>`、最初のコマを指す`https://dl.ndl.go.jp/pid/<資料ID>/1/<コマ>`等）を書きます（GLYPH-07）。
- その版の`text.sources`のEvidenceでこのSourceを指し、各`locator`に、布告文・条文と、頁または画像のコマを書きます（GLYPH-07）。見開きの1コマに右頁と左頁がある場合は、どちらの頁かも書きます（例: `第三十六號 布告文（80コマ左頁）`、`第一條〜第四百三十條（83コマ右頁〜111コマ左頁）`）。紙面に頁番号が印刷されていれば、`（80コマ左頁、一〇一頁）`のように併記してかまいません。
- 配布本と照合していない範囲が残るので、`text.glyphCheck`は`unverified`とします（GLYPH-07、GLYPH-10）。読めない字・決められない字の注記（GLYPH-02、GLYPH-06の3a・6）は、『法令全書』の字を読めるか・決められるかで判断します。後で配布本を確認できたら、配布本を別のSource（`kind: promulgation`）として登録し、収録した本文の全範囲を照合したうえで`verified`に改めます。
- 国立国会図書館デジタルコレクションの画像は、IIIFの画像APIで原寸のまま取得できます（`https://dl.ndl.go.jp/api/iiif/<資料ID>/R<7桁のコマ番号>/full/full/0/default.jpg`。80コマなら`R0000080`。2026年12月に確かめた形です）。このURLを取得元として記録し（[取得元の記録](source-artifacts.md#取得元の記録)）、画像は[原典の画像等を保存するとき](source-artifacts.md)に従って保存します。『法令全書』は1巻の数十コマを使うことがあるので、[容量](source-artifacts.md#置き場所と複製)に気を付けてください。

#### 収めないもの

『法令全書』は編纂物なので、紙面には布告等の本文でないものも印刷されています。次のものは版の本文に含めません。

- 編纂者が見出しに付けた「○」
- 「（七月十七日　輪廓附）」等の、編纂者による注記
- 頭註、「（沿革）」
- 目次と、その頁番号
- 柱（各頁の欄外の書名・年・頁等）

#### 紙面の表記の写し方

紙面の表記は、印刷されたとおりに写します（[文字保存方針](../CONTRIBUTING.md#文字保存方針)、CHAR-02）。

- 合字の「ヿ」（U+30FF）は、「コト」に開きません。
- 踊り字の「ヽ」等は、印刷された記号のまま写します（GLYPH-08）。
- 送りがなの「子」（ネ）は、「子」のまま写し、「ネ」に改めません。
- Wikisource等の翻刻は、e-Govの本文と同じく下書きにだけ使い、`text.sources`に挙げません。翻刻の凡例が、合字・踊り字・送りがなの「子」等を書き下していることや、字体をJIS第1・第2水準の範囲の字に置き換えていることがあります。下書きにした場合は、紙面と字ごとに照合して戻してください。旧字体（內・狀・產・盜等）は、特に置き換えられやすい字です。

#### 誤植の扱い

『法令全書』の誤植と見られる箇所は、次のように扱います。

- 字句は、紙面のまま写し、直しません。誤植と判断した根拠（目録、前後の番号、正誤等）は、その本文を加えたコミットの本文に書きます。
- 構造の見出しの誤植（第三節と第五節の間の「節四節」、二つ目の「第百二十條」等）は、見出しのラベルを紙面のまま書き、種類と番号を`heading`のマーカーで与えます（[loj/v1alpha4のHEAD-05](https://github.com/law-of-japan/loj-spec/blob/main/spec/v1alpha4/04-headings.md#head-05-底本の誤りのある見出し)）。
- 号の表示番号と本文の間に区切りがない場合（「一重罪」等）は、空白を加えずに書き、表示番号の字数をマーカーの`display-length`に書きます（[loj/v1alpha4のDISP-01](https://github.com/law-of-japan/loj-spec/blob/main/spec/v1alpha4/05-directives.md#disp-01-表示番号)）。
- `heading`のマーカーと`display-length`による書き方は、`loj/v1alpha4`で加わったものです。`loj/v1alpha3`以前の組で書いたリポジトリで要るときは、先に、そのリポジトリを`loj/v1alpha4`を含む組に上げます。

#### 起こし方の記録

『法令全書』から起こした版は、紙面のどこから何を収め、何を収めず、どの表記を紙面に戻し、何を確かめていないかを、法令リポジトリの`docs/transcription.md`に書くことを勧めます。`docs/`は正本のデータの外のファイルなので（CHG-01）、版の記録を変えずに書き足せます。書くことは、配布本を探した範囲、底本と画像の取得元、紙面の位置（布告文・目録・条ごとのコマと頁）、収めなかったもの、紙面に戻した表記、翻刻から直した字句、誤植と見られる箇所、字体の判断、残っている確認です。例として、[明治十三年太政官布告第三十六號（刑法）の記録](https://github.com/law-of-japan/yv56z0jf36/blob/main/docs/transcription.md)を参照してください。

#### 施行期日を後の布告等で定めた場合

施行期日を後の布告等で定めた場合（「但實際施行ノ期日ハ追テ布告スヘキ事」等）は、[未施行の法令がある場合の取り扱い](#未施行の法令がある場合の取り扱い)のとおり記録します。施行期日を定めた布告等は、『法令全書』の該当する巻で本文を確かめ、登録台帳に本文を収録しないRecord（`collection`が`notCollected`）として登録し、施行時点の`determinedBy`から指します（TIME-04）。その布告等の法令リポジトリは作らなくてかまいません（[法令リポジトリを作るとき](creating-a-repository.md)）。

## 文字の扱い

[文字保存方針](../CONTRIBUTING.md#文字保存方針)は、仕様の文字の要件（CHAR-01〜05）と字体注記（GLYPH-01〜11）で具体化されています。両者に矛盾はありません。方針で「別途定めます」とした事項のうち、次は仕様で定めました。

- 方針の各項目は、CHAR-01（コードポイント列の保持、正規化の禁止）、CHAR-02（字体の自動変換と踊り字の展開の禁止）、CHAR-03（異体字セレクタ）、CHAR-04（決められない字と判読困難な字）、CHAR-05（派生処理の分離）に対応します。
- 判読困難な字、Unicodeで表せない字、対応を決められない字は、本文に〓（U+3013）を置くか、決めた字を置いたうえで、版ごとの`glyphs.yaml`に注記します（GLYPH-02、GLYPH-03）。私用領域の文字やU+FFFD、画像を本文に置いてはいけません。
- コードポイントの選び方は、GLYPH-06に従います。統合漢字とCJK互換漢字のどちらに当たるか決められない場合は、統合漢字を置いて`ambiguous`として注記し、互換漢字を推測で選びません。
- 本文の中のCJK互換漢字と異体字セレクタ付きの字には、すべて注記を付けます（GLYPH-11）。正規化による変化を検出できるようにするためです。
- 踊り字は原典に印刷された記号のまま転記します（GLYPH-08）。原典の中で消して書き直した箇所は、訂正後の字句を本文に置き、訂正を注記します（GLYPH-09）。
- 字体の根拠は、公布された本文（官報と官報正誤。布告等の頒布で公布された法令では配布本）です。公布された本文で決められない字に限り、ほかの原典資料（御署名原本、『法令全書』等）で確かめます（GLYPH-07）。配布本を確認できない箇所を『法令全書』等から起こす場合は、[布告等の頒布で公布された法令](#布告等の頒布で公布された法令)によります。
- 原典の字体と照合したかどうかは、history.yamlの`text.glyphCheck`（`verified`／`unverified`）で示します。注記がないことを、原典どおりであることの根拠にはしません（GLYPH-10）。
- 既存データの移行手順は、[旧リポジトリから原典による再構築への移行の手順](https://github.com/law-of-japan/loj-spec/blob/main/docs/migration-from-legacy.md)で定めました。既存の本文は取り込まず、原典から作り直します（REB-03）。

原典照合の文字単位の比較規則と、派生処理の仕様は、引き続き未決定です。

原典の表記を記録するデータ（`law.yaml`の`law.number`、登録台帳の番号主張の`raw`、時点値の`raw`等）は、原典の表記をそのまま記録します（CHAR-01、REG-03、TIME-02）。コミットメッセージ等での[法令番号の表記の統一](committing-and-merging.md#法令番号の漢数字での表記)は、これらのデータには適用しません。

## 照合記録

照合記録（`versions/<revision_id>/collation.yaml`）は、本文の箇所ごとに、原典のどの画像等のどこと照合したかを記録するファイルです。新しく収録する本文のある版には、置くことを勧めます。必須ではありません（COLL-01）。条の多い法令等では、置かずに収録し、後から加えてもかまいません。

- 照合記録があると、検査器が原典照合（`L3/sourceMatch`）で、本文と、原典から別に起こした字（`transcription`）を比べられます。照合記録がない版や、項目のない箇所は、違反ではなく判定不能になります（SRCM-02）。
- `transcription`は、原典を見て起こします。本文を写してはいけません。写すと必ず一致し、照合になりません。OCRの出力そのものも、比較の基準にしません（COLL-01）。
- `evidence`には、照合した箇所の`locator`と、その画像等の`digest`（`artifacts`）を書きます。`digest`がないと判定不能になります（SRCM-02）。
- 人が原典と照合して確かめるまでは、`verification`を`unverified`とし、`reason`に理由（「人の確認を受けていない」等）を書きます。
- 例は、[教育基本法（昭和二十二年法律第二十五号）の照合記録](https://github.com/law-of-japan/kfyevv8xbz/blob/main/versions/nh7mm099/collation.yaml)を参照してください。

## 未施行の法令がある場合の取り扱い

- 未施行の改正を、別のブランチ（従来の`not_entered_into_force`ブランチ）で表すことはやめます。未施行の改正も、mainブランチの`history.yaml`に一つの版として記録します。
- 施行日が確定している場合は、その日付を施行時点（`effective`）に`state: date`で記録します。
- 「政令で定める日」のように施行日が法令上まだ定まっていない場合は、施行時点を`state: pending`とし、定め方の原文を`raw`に、委任先・条件を`delegation`に記録します（TIME-01、TIME-04）。このような版も登録できます（REV-04）。
- 施行期日政令等で施行日が確定した場合は、施行時点を`state: date`に改め、確定前の定め方を`delegation`に残し、確定させた根拠を`determinedBy`に記録します（TIME-04）。確定前の値を消してはいけません。このとき、revision_idは変えません（REV-01）。この変更の種類は`metadata`です。
- 施行は、ブランチの進め方では表しません。`history`ブランチ等の派生ビューは、施行日が確定している版をその日の到来によって加えることができますが、期日未確定・条件付き・併存する版を自動で進めることはしません（VIEW-06）。

## 参照の書き方

### 参照の種類

法令やその版を指し示すときは、仕様の参照の形式を使います（FIXREF-01）。

| 種類 | 指すもの | 用途 |
|---|---|---|
| Record参照 | 法令そのもの | 法令を指す |
| Revision参照 | 法令のある状態（版） | 「この法令のこの状態」を指す。記録訂正等で指す内容が変わり得る |
| 固定参照 | 版の記録版（正本のコミット） | 引用・検証の対象になった本文・根拠を固定する |

- データ（history.yaml、glyphs.yaml、登録台帳等）の中では、構造化形式（RecordRef、RevisionRef、FixedRef）で書きます。版をrevision_idで指し、表示用のラベルや施行日で指してはいけません（FIXREF-01）。
- データの外（Issue、PR、文書、外部サイト等）で引用するときは、次の文字列表記を使います（FIXREF-02）。`<space>`は登録空間の識別子です。

  ```text
  loj:<space>/<record>/<revision>                 # Revision参照
  loj:<space>/<record>/<revision>@<commit>        # 固定参照
  loj:<space>/<record>/<revision>@<commit>#<node> # 固定参照とノード
  ```

- 固定参照の`<commit>`は、正本ブランチ（`main`）から到達できるコミットの完全なハッシュとします。短縮形、ブランチ名、タグ名は使えません（FIXREF-04）。作業ブランチのコミットは固定参照に使えません。
- 条などのノードを指せるのは、固定参照だけです。Revision参照にノードを付けてはいけません（FIXREF-07）。
- GitHub等のURLは、参照を解決した結果の一つにすぎません。URLを参照そのものとして案内しないでください（FIXREF-02）。
- `history`ブランチのタグはRevision参照として扱い、`history`ブランチのコミットを固定参照として案内してはいけません（VIEW-04）。

既存のリポジトリの旧コミットや`blob/master/…`へのリンクの扱いは、[従来のリンク](migrating-legacy-repositories.md#従来のリンク)を参照してください。

### 本文の中のリンク

- 従来は、本文の「第ｘ条」や「○○法」の部分にリンクを付加していましたが、これをやめます。法令の中の参照の印（L2）は、`loj/v1alpha3`で定められました（[REF-02〜07](https://github.com/law-of-japan/loj-spec/blob/main/spec/v1alpha4/08-references.md)）が、付けるかは任意です（REF-07）。このプロジェクトで印を付けるかは決めていないので、決めるまでは、本文に印もリンクも付加しません。
- 原典から本文を起こすときは、旧リポジトリのリンクを含め、原典にないものを本文に持ち込みません。
