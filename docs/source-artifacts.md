# 原典の画像等を保存するとき

原典資料の画像やPDF等（Artifact）を取得し、保存し、記録するときに確かめてほしい規則です。参加する前に、[CONTRIBUTING.md](../CONTRIBUTING.md)を読んでください。どの資料から本文を起こすかは、[本文・データを書くとき](writing-data.md#原典資料)を参照してください。

## 記録と保存先の分担

原典の画像等は、内容のハッシュ（SHA-256）だけで同一性を持たせ、保存先は記録に含めません（[DDR-040](https://github.com/law-of-japan/loj-spec/blob/main/docs/design-decisions/040-artifacts.md)）。

- Sourceは「どの資料か」、Evidenceの`locator`は「資料のどこか」、Artifactは「どのバイト列か」を表します。「どこから取れるか」（保存先）は記録せず、このガイドラインで決める運用で解決します。
- 新しく書くデータ（`loj-history/v1alpha2`）では、Sourceの`artifacts`に`digest`（`sha256:`と小文字の16進64桁）と`mediaType`を書き、Evidenceの`artifacts`からその`digest`を指します（[TYPE-02、TYPE-03](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/05-types.md)）。保存先のパスやURLは書きません。書き方は[`artifacts`の書き方](#artifactsの書き方)にあります。
- `loj-history/v1alpha1`で書いた既存の法令リポジトリにはこの欄がないので、Sourceの`fixed`の文字列にハッシュを書きます（[`loj-history/v1alpha1`の間の`fixed`の書き方](#loj-historyv1alpha1の間のfixedの書き方)）。
- ハッシュの一致は、記録したときと同じバイト列であることだけを示します。官報等の真正な写しであることは示しません（TYPE-02）。出どころは[取得元の記録](#取得元の記録)で、字体を保持するかは`glyphPreservation`で示します。

保存先を記録しないので、保存方式を後で変えても、法令リポジトリの正本は直さずに済みます。

## 保存方式

原典の画像等は、法令リポジトリの外の**共通アーカイブ**（ハッシュで引く格納庫）に、一つのバイト列を一度だけ置きます。法令リポジトリのGitには置きません。

| 方式 | 採否 | 理由 |
|---|---|---|
| 各法令リポジトリにGitで置く | 採らない（既存の画像は[残す](#既存の画像)） | Gitの履歴に入った画像は、後で消しても容量が減らず、cloneとCIのたびに転送されます。履歴の書き換えは固定参照を壊すので、減らす手段がありません |
| Git LFS | 採らない | ホスティングの容量・帯域の課金と方針に依存し、リポジトリをまたぐと重複します。取得先がリダイレクトするので、検査器の`--artifact-base`でも引けません |
| 共通アーカイブ | **採る** | 同じ画像を一度だけ置き、複製で保存性を保ちます。保存先を移っても記録は変わりません |
| 公開元のURLだけ | 採らない | リンク切れや再符号化で内容が変わります。出どころの記録（`retrieved.from`）にだけ使います |

[原典画像の容量と重複率](source-image-estimate.md)の実測では、本文を収録した7件の画像は各リポジトリに置くと148.61 MB、同じ画像を一つにまとめると138.20 MBで、重複率は7.0%でした。今の範囲では、まとめて減る量は小さく、共通アーカイブを選ぶ主な理由は重複ではありません。1版あたり13.51 MBの画像が、Gitに置けば法令リポジトリの履歴に消せずに積もり続けることと、複製と検証を一か所で行えることです。整備法のように一つの改正法が多くの法令を改める場合の重複は、まだ測れていません。

『法令全書』を底本にする版（[布告等の頒布で公布された法令](writing-data.md#布告等の頒布で公布された法令)）は、1巻の数十コマを使うことがあり、1版あたりの量が上の平均より大きくなります。

- 明治13年太政官布告第36号（旧刑法）では、32コマで83,902,727バイト（約84 MB）でした。[yv56z0jf36](https://github.com/law-of-japan/yv56z0jf36)の`history.yaml`の`fixed`に挙げた画像の、`loj-artifacts`での大きさの合計です。
- 『法令全書』の1コマには複数の法令が載るので、同じ巻から起こす法令の間では画像が重複します。
- 『法令全書』の画像を加えるPRでは、加えた後の`artifacts/`の合計を書き、1次の置き場所の上限の1 GB（[置き場所と複製](#置き場所と複製)）に近づいていないかを確かめます。

### 置き場所と複製

- 共通アーカイブは、**暫定の置き場所**として、GitHubの専用のリポジトリ`law-of-japan/loj-artifacts`に置きます。これを1次の置き場所とします。費用とアカウントの準備なしにすぐ作れるためです。
- 1次の置き場所とは別の事業者に、同じ内容の複製を1か所以上置きます（合わせて2か所以上）。複製の所在は、`loj-artifacts`の`README.md`に列挙します。今の複製と同期の方法は、[複製への同期](#複製への同期)にあります。
- 画像は`artifacts/<SHA-256の小文字16進64桁>.bin`に置きます。媒体型によらず拡張子は`.bin`とし、媒体型は記録の`mediaType`で示します。検査器が手元で読む置き場所（法令リポジトリの`artifacts/<16進>.bin`）と同じ形です。
- `loj-artifacts`はGit LFSを使わず、`.gitattributes`ですべてのファイルを改行の変換から外します（`* -text`）。
- GitHubのリポジトリは、容量の点で最終の置き場所になりません。一つのリポジトリの大きさは、GitHubが推奨する1 GB（1,000,000,000バイト）までとします。1版あたり13.51 MBでは約74版分で、[law-of-japan/loj-spec#130の概算](https://github.com/law-of-japan/loj-spec/issues/130#issuecomment-7314502424)（法律だけで100 GB規模）には足りません。リポジトリを分けても、同じ問題が続きます。
- 1 GBを超える前に、最終の置き場所（オブジェクトストレージ等。2事業者以上）と、その費用・管理者・追加の権限を、このガイドラインのリポジトリのissueで決め、移します。最終の置き場所でも、`<ベースURL>/<16進>.bin`をリダイレクトせずに返す形にして、検査器の`--artifact-base`で引けるようにします。
- 移しても、法令リポジトリの正本は変わりません。保存先を記録していないためです。`loj-artifacts`のコミットはどの記録からも参照されないので、最終の置き場所へ移し終えた後は、`loj-artifacts`を縮めたり閉じたりしてもかまいません。法令リポジトリの履歴と違い、こちらは後で減らせます。移し終えるまでは、[追加の手順](#追加の手順)のとおり、加えるだけで変えたり消したりしません。

### ハッシュでの引き方

`digest`が`sha256:<16進>`の資料は、どの置き場所でも`artifacts/<16進>.bin`にあります。

- 1次の置き場所からは、次のURLで取得できます。リダイレクトしないので、[loj-validator](https://github.com/law-of-japan/loj-validator)の`--artifact-base`にそのまま渡せます。URLはブランチ（`main`）を指しますが、ファイル名がハッシュで、取得したバイト列はハッシュで照合するので、ブランチが進んでも同じ名前のファイルの内容は変わりません。ただし、誤った上書き等に備えて、取得したバイト列は必ずSHA-256で記録の`digest`と照合してから使います。検査器（`L3/sourceMatch`）は、手元の`artifacts/`から読んだ場合も`--artifact-base`から取得した場合も、この照合を行い、一致しなければ使いません。検査器を通さずに画像を開くときは、人がSHA-256を求めて照合します。

  ```text
  https://raw.githubusercontent.com/law-of-japan/loj-artifacts/main/artifacts/<16進>.bin
  ```

  ```sh
  loj-validator check REPO --check L3/sourceMatch --format json \
    --artifact-base https://raw.githubusercontent.com/law-of-japan/loj-artifacts/main/artifacts
  ```

- 手元で検査するときは、使う資料を法令リポジトリの`artifacts/`に同じ名前で写します。検査器は既定でネットワークから取得しません。法令リポジトリの`artifacts/`は、手元の検査のための置き場所なので、コミットしません（`.gitignore`に`/artifacts/`を加えます）。CIで検査するときも、`--artifact-base`で毎回取得するより、その版が引く資料だけを`artifacts/`に写すかキャッシュすることを勧めます。`raw.githubusercontent.com`は、繰り返し取得するとレート制限を受けることがあります。
- 取得したバイト列のSHA-256がファイル名と違う場合は、その置き場所の欠陥です。そのバイト列を使わず、ほかの複製から取り直し（取得に失敗した場合も、ほかの複製から取ります）、`loj-artifacts`のissueで報告します。記録の`digest`は書き換えません。

### 追加の手順

1. 資料を公開元から取得し、取得したバイト列のSHA-256を求めます。画像を編集・再圧縮・切り抜きしてはいけません。取得したままのバイト列を置きます。1ファイルは16 MiBまでとします（検査器が読む上限です。GitHubの上限の100 MBより小さい値です）。超える資料は加えず、このガイドラインのリポジトリのissueで扱いを決めます。
2. 公開元の利用条件を確かめます。再配布できない資料は、共通アーカイブに加えません。その資料は、ハッシュと取得元だけを記録します。
3. `loj-artifacts`の作業ブランチで、`artifacts/<16進>.bin`として加え、PRを出します。PRには、その資料を記録する法令リポジトリのPR、[取得元](#取得元の記録)（取得したURLと取得日）、2で確かめた利用条件の根拠（利用規約のURL等）を書きます。同じ名前のファイルがすでにあれば、加える必要はありません。
4. レビューでは、各ファイルのSHA-256がファイル名と一致すること、利用条件の根拠が書かれていて再配布できること、既存のファイルを変えたり消したりしていないことを確かめてからマージします。共通アーカイブのファイルは、加えるだけで、変えたり消したりしません。
5. マージした後、すべての置き場所から同じファイルを取得し、SHA-256がファイル名と一致することを確かめます。さくらの複製は、[同期のワークフロー](#複製への同期)が成功すれば、確かめたことになります。すべての置き場所に揃うまで、その資料を引く法令リポジトリのPRはマージしません。

## 複製への同期

複製は、さくらのオブジェクトストレージ（石狩第1サイト）に置きます（[#43](https://github.com/law-of-japan/loj-repository-management-guideline/issues/43)）。

- `loj-artifacts`の`main`にファイルが加わると、ワークフロー`sync-replica`が、複製にまだないファイルを送り、公開のURLから取得してSHA-256を照合します。既存のファイルは、上書きも削除もしません。使い方は、`loj-artifacts`の`README.md`の[複製への同期](https://github.com/law-of-japan/loj-artifacts#複製への同期)にあります。
- 複製は、PDF・JPEG・PNGに媒体の種類（`Content-Type`）を付けて返すので、ブラウザで直接開けます。閲覧サイト（[loj-site](https://github.com/law-of-japan/loj-site)）は、出典の資料を複製へリンクします。複製を移したり閉じたりするときは、その前に閲覧サイトのリンク先を直します。
- 同期が失敗したときは、原因を直してから`sync-replica`を手動で実行し、揃ったことを確かめます。揃うまで、その資料を引く法令リポジトリのPRはマージしません。
- `loj-artifacts`へのPRがマージされ、複製に揃うまでは、作業者が取得した画像を手元に保存し、取得した直後に手元とは別の場所にも控えを取ります。控えのSHA-256が取得したときのハッシュと一致することを確かめます。
- GitHubの外に持つ`loj-artifacts`のclone（控え）は、必須ではありません。予備として持ってかまいません。

## 既存の画像

祝日法（[19480720-law-178](https://github.com/law-of-japan/19480720-law-178)）等の`main`の`docs/sources/`に入っていた画像は、`loj-artifacts`を作ったときに共通アーカイブに加えました（[law-of-japan/loj-artifacts#1](https://github.com/law-of-japan/loj-artifacts/pull/1)）。法令リポジトリの`docs/sources/`の画像は、下の4のとおり、`fixed`のパスを`digest`に置き換えるまで置いたままにします（[law-of-japan/loj-spec#130の決定](https://github.com/law-of-japan/loj-spec/issues/130#issuecomment-7379775749)）。`docs/sources/`は正本のデータの外のファイルなので（CHG-01）、置いたままでも、後で移しても、正本は変わりません。

まだ加えていない画像があれば、法令リポジトリごとに次の順で移します。

1. `main`の最新のコミットで、`history.yaml`の`fixed`がハッシュを挙げている画像を数えます。`docs/sources/`のIIIFマニフェスト、切り抜き、`downloads.json`等、`fixed`がハッシュを挙げていないファイルは、移す対象ではありません。
2. 各画像のバイト列のSHA-256を求め、`fixed`と`downloads.json`のハッシュと一致することを確かめます。一致しない画像は移さず、その法令リポジトリのissueで報告します。
3. 一致した画像を、[追加の手順](#追加の手順)に従って共通アーカイブに加えます。同じ画像がすでにあれば（[原典画像の容量と重複率](source-image-estimate.md)の改正元と改正先の共有等）、加えずに済みます。
4. 法令リポジトリの`docs/sources/`の画像は、`history.yaml`を`loj-history/v1alpha2`へ移し、`fixed`のパスを`artifacts`の`digest`に置き換えるまで消しません。`fixed`の文字列がパスで画像を指している間に消すと、最新の記録版からその画像を辿れなくなるためです。消す前に、その画像がすべての置き場所に揃い、SHA-256が一致することを確かめます。消すときも、Gitの履歴を書き換えてはいけません（[ブランチの取り扱い](committing-and-merging.md#ブランチの取り扱い)）。過去のコミットは画像を持ち続けるので、消しても容量は減りません。消す目的は、新しく取り出すときに不要な画像を作業ツリーに置かないことだけです。

`docs/sources/downloads.json`は、画像を消した後も残します。取得元の記録だからです。

## `artifacts`の書き方

`loj-history/v1alpha2`では、取得した一つのファイルを、Sourceの`artifacts`の一つの要素に書きます（[TYPE-02](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha3/05-types.md#type-02-source)）。外部の資料に、`fixed`の文字列は使えません。

```yaml
sources:
- id: egov-revisions
  kind: egov
  title: e-Gov法令API v2 法令履歴一覧 411AC0000000127（2026年12月28日取得）
  uri: https://laws.e-gov.go.jp/api/2/law_revisions/411AC0000000127
  artifacts:
  - digest: sha256:b766fec3c889db4999d7c7889f220cf6e00a93c50b33dbbd762e823e7bd2ee7f
    mediaType: application/json
    size: 987
    retrieved:
      from: https://laws.e-gov.go.jp/api/2/law_revisions/411AC0000000127
      at: '2026-12-28'
```

- `digest`と`mediaType`は必須です。`size`（バイト数）と`retrieved`（[取得元の記録](#取得元の記録)）は、仕様では任意ですが、書いてください。資料の一部だけを収めるファイルには、`part`に頁やコマを書きます。
- 同じSourceの中で、同じ`digest`を二度書きません（TYPE-02）。
- Evidenceには、`locator`に加えて、その箇所が載っているファイルの`digest`を`artifacts`に書きます。Evidenceに書けるのは、`source`が指すSourceの`artifacts`にある`digest`だけです（TYPE-03）。原典照合は、`digest`のないEvidenceを使えません（SRCM-02）。

## `loj-history/v1alpha1`の間の`fixed`の書き方

この節は、`loj-history/v1alpha1`で書いた既存の法令リポジトリのためのものです。

`loj-history/v1alpha1`では、LoJの外の資料の`fixed`は、固定の手段を記述した文字列です（[TYPE-02](https://github.com/law-of-japan/loj-spec/blob/main/spec/common/v1alpha1/05-types.md)）。書式は仕様で定めていないので、`loj-history/v1alpha2`の`artifacts`へ機械的に移せるように、次の形で書きます。この形は推奨で、仕様の要件ではありません。LoJの中の資料は、これまでどおりFixedRef（mapping）で書きます。

```yaml
sources:
- id: src-goshomei-s48-10
  kind: promulgation
  title: 国民の祝日に関する法律の一部を改正する法律・御署名原本・昭和四十八年・第二巻・法律第一〇号（国立公文書館 御46243100）
  uri: https://www.digital.archives.go.jp/file/689066
  glyphPreservation: preserved
  fixed: sha256:58c47631b3bc0fd234dc7bac2d66b76f3dcf3f38d1141c46df842a611877c0b2 image/jpeg 1画像; sha256:9a8ef69494779af1be76ac181840698d12330196a5fd4b6db03feeb8756be6b2 image/jpeg 2画像
```

- 一つのArtifact（取得した一つのファイル）を一つの項目とし、項目を`; `（セミコロンと空白）で区切ります。
- 各項目は、`sha256:`と小文字の16進64桁、空白、媒体型（`image/jpeg`等）の順に書きます。媒体型には、パラメータ（`; charset=…`等）を付けません。その後に、空白に続けて、その資料のどの部分か（`1画像`、`2頁`等、Evidenceの`locator`と同じ書き方。`artifacts`の`part`に当たります）を書いてかまいません。部分の表記には`;`を使いません。媒体型の後の空白から項目の終わりまでが部分の表記なので、部分の表記には空白を含めてかまいません。
- 同じSourceの中で、同じハッシュを二度書きません。
- 保存先のパス（`docs/sources/…`）やURLは書きません。保存先は記録しないからです（[記録と保存先の分担](#記録と保存先の分担)）。

`loj-history/v1alpha2`へ移すときは、各項目を次のように`artifacts`の一つの要素に移します。

| `fixed`の項目 | `artifacts`の要素 |
|---|---|
| `sha256:<16進>` | `digest` |
| 媒体型 | `mediaType` |
| 部分の表記 | `part` |
| `downloads.json`の同じハッシュの項目の`url`・`retrieved` | `retrieved.from`・`retrieved.at` |
| 手元または共通アーカイブのバイト列の長さ | `size` |

これまでの書き方の文字列は、書き直さなくてかまいません。書き直すなら、`metadata`のコミットで行います。移すときは、次のように扱います。

- `docs/sources/kanpo-19480720-1.jpg SHA-256 0f5a…`のように、パスと`SHA-256`と16進64桁を並べた文字列は、16進64桁を`digest`に移せます。媒体型は、そのパスの画像のバイト列で確かめます。
- `docs/sources/checksums.json に…SHA-256を記録`のように、ハッシュを別のファイルに置いた文字列は、同じコミットのそのファイルからハッシュを取り、画像のバイト列と一致することを確かめてから移します。
- ハッシュのない文字列（ハッシュを置いたファイルもないもの）は、機械的には移せません。資料を取り直してハッシュを求め、本文と照合し直してから`artifacts`に書くか、`artifacts`を書かずに`uri`だけの、未固定の資料として残します。

## 取得元の記録

`loj-history/v1alpha2`では、取得元を`artifacts`の`retrieved`に記録します。`docs/sources/downloads.json`は、置かなくてかまいません。作業の記録として置く場合は、ハッシュ、取得元、取得日を`artifacts`と一致させます。

`artifacts`の`retrieved.from`（取得したURL）と`retrieved.at`（取得した年月日）は、そのバイト列の出どころの記録で、保存先ではありません（TYPE-02）。

- `retrieved.from`には、実際にバイト列を取得したURL（IIIFの画像APIのURL等）を書きます。図書館での印刷のスキャン等、URLのないものは、得た所と方法を書きます（例: `官報情報検索サービス（枚方市立中央図書館で印刷）`）。資料の閲覧ページは、Sourceの`uri`に書きます。
- 共通アーカイブや手元のパスを`retrieved.from`に書いてはいけません。後で公開元の内容が変わっても、`retrieved`と`digest`は書き換えません。

`loj-history/v1alpha1`の間は、取得元を法令リポジトリの`docs/sources/downloads.json`に記録します。これは正本のデータの外のファイルで（CHG-01）、`loj-history/v1alpha2`へ移すときの`retrieved`の元になります。取得したファイルごとに、次の要素を持つ項目を並べます。

```json
[
  {
    "file": "kanpo-19480720-1.jpg",
    "url": "https://dl.ndl.go.jp/api/iiif/2962986/R0000001/full/full/0/default.jpg",
    "sha256": "0f5a9fd94bf9dda5df31c4c58a23cf67041c683c68cc876899b010b57afbb728",
    "retrieved": "2026-11-16"
  }
]
```

| 要素 | 内容 | 移す先 |
|---|---|---|
| `file` | 取得したときのファイル名。作業の便宜のためのもので、保存先ではありません | 移しません |
| `url` | 取得したURL | `retrieved.from` |
| `sha256` | 取得したバイト列のSHA-256（小文字の16進64桁） | `digest`（`sha256:`を付けます） |
| `retrieved` | 取得した年月日（`YYYY-MM-DD`） | `retrieved.at` |

- 同じファイルを別の日に取り直して同じバイト列だった場合は、最初に取得した項目を残します。違うバイト列だった場合は、別のArtifactとして別の項目を加えます。
- `downloads.json`のハッシュと`fixed`のハッシュは、同じファイルについて一致させます。
