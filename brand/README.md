# ブランド素材（アイコン・ヘッダー）

LoJ（Law of Japan）のウェブサイト・GitHub組織・公式SNSアカウントで共通して使うアイコンとヘッダー画像の正本をここに置きます。

## 意匠と配色

- **モチーフ**: 制定から現在まで連なる「版の鎖（タイムライン）」と、重なり合う縦書きの法令の頁（原典）を抽象化した幾何学マークです。政府や司法の公式機関と誤認されないよう、菊紋・桐紋・天秤などの公的紋章は使いません。
- **配色**: 閲覧サイト・仕様サイトと同じ[デジタル庁デザインシステム](https://design.digital.go.jp/dads/)（DADS）のトークンから選んでいます。

| 役割 | 色 | DADS トークン |
|---|---|---|
| 主色（地色・縦線） | `#00428c` | `--color-primitive-light-blue-1000` |
| 補助色（過去の版・版の鎖） | `#97d3ff` | `--color-primitive-light-blue-300` |
| 前景（今の版・現在ノード） | `#ffffff` | `--color-neutral-white` |

ヘッダー画像の背景グリッド線・背面頁・タイムラインの階調には、上の主色と補助色をもとにした中間色（`generate.py` 内で混色して算出）を使っています。

## ヘッダーのタグライン

ヘッダー画像には、[タグライン](../docs/vision.md)「その条文、いつから？ なぜ？」を左上に、版の鎖と頁を右に置きます。左下はXの丸アイコンが重なるので、何も置きません。

文字はNoto Sans JP（太さ700）を輪郭にしたものです。見る環境に書体がなくても、同じ形で表示されます。

## ファイル一覧

| ファイル | 仕様 | 主な用途 |
|---|---|---|
| `icon.svg` | 512×512 SVG（正方形） | アイコンのベクターマスター |
| `favicon.svg` | 512×512 SVG（角丸 `rx="64"`） | モダンブラウザ向けファビコン（`loj-site`・`loj-spec-site`） |
| `favicon.ico` | 16 / 24 / 32 / 48px マルチサイズ ICO | 従来ブラウザ互換・ルート配置用（`loj-site`・`loj-spec-site`） |
| `favicon-32x32.png` | 32×32 PNG（角丸） | 高解像度タブ向け PNG ファビコン |
| `favicon-16x16.png` | 16×16 PNG（角丸） | 標準タブ向け PNG ファビコン |
| `apple-touch-icon.png` | 180×180 PNG（正方形・透過なし） | iOS / iPadOS ホーム画面アイコン（`loj-site`・`loj-spec-site`） |
| `icon-192.png` | 192×192 PNG（正方形・透過なし） | Android / Web App Manifest 用 |
| `icon-512.png` | 512×512 PNG（正方形・透過なし） | `loj-site` の共通 `og:image`（`twitter:card="summary"`） |
| `github-org-icon-1024.png` | 1024×1024 PNG（正方形・透過なし） | GitHub 組織アイコン・X（Twitter）プロフィール画像 |
| `twitter-header.svg` | 1500×500 SVG | X（Twitter）ヘッダーのベクターマスター |
| `twitter-header-1500x500.png` | 1500×500 PNG | X（Twitter）ヘッダー画像（タグライン入り。左下の丸アイコン重複を避けた構図） |
| `generate.py` | Python スクリプト（要 Pillow 9.1 以降） | 上記の SVG・PNG・ICO をすべて生成する |
| `tagline_path.py` | Python のデータ | タグラインの輪郭。`outline_tagline.py` が書き出す（手で直さない） |
| `outline_tagline.py` | Python スクリプト（要 fontTools と Noto Sans JP の可変フォント） | タグラインの文言・書体・大きさを変えるときだけ使う |

## 作り直し方

色や形を改めるときは、Pillow 9.1 以降を入れた環境で `generate.py` を直して実行し、生成されたファイルをこのディレクトリへコミットします。あわせて、各サイト（`loj-site/loj_site/assets/`・`loj-spec-site/loj_spec_site/assets/`）の該当ファイルも更新します。

```sh
python brand/generate.py
```

タグラインの文言・書体・大きさ・位置を改めるときは、先に `outline_tagline.py` を直して実行し、輪郭を書き出し直します。

```sh
python brand/outline_tagline.py <NotoSansJP-VF.ttf のパス>
```
