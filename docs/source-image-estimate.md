# 原典画像の容量と重複率

[保存方式の検討](https://github.com/law-of-japan/loj-spec/issues/130#issuecomment-7314502424)のために、本文を収録した7件の原画像を調べた。各リポジトリに置くと合計148.61 MB、同じ画像を一つにまとめると138.20 MBになる。共通アーカイブを2か所に置くには合計276.40 MBを要する（1 MB = 1,000,000バイト）。いずれも現時点の画像だけの量で、Gitでは差し替えや削除の後も過去のコミットが古い画像を持ち続ける。

## 集計の範囲と版数

[登録台帳の10件](https://github.com/law-of-japan/loj-registry/tree/17b07de7c196927f4ff4a309d3a1b9498c8e7841/records)をRecordの法令番号で分けると、法律8件、政令2件、府省令その他0件。本文未収録の法律1件と政令2件は版数不明として除いた。法律7件のうち1版が4件、2版が2件、3版が1件で、中央値は1版、平均は1.57版。移行途中なので、法令の生涯の版数や全国の法令の分布は推定できない。

各リンクは集計したコミットを指す。版数は`history.yaml`の`revisions`の要素数。官報と御署名原本の欄は`docs/sources/`にある原画像のファイル数で、見開きも1コマを1枚と数えた。

| 法令 | 版数 | 官報 | 御署名原本 |
|---|---:|---:|---:|
| [民法](https://github.com/law-of-japan/18960427-law-89/tree/d2872ccd75bf3469e8bb2344feb3d3631aca240f) | 1 | 19 | 0 |
| [労働省設置法（昭和22年）](https://github.com/law-of-japan/19470831-law-97/tree/569b34531f4fd998bf1557c5606d727e7db1f964) | 2 | 6 | 1 |
| [祝日法](https://github.com/law-of-japan/19480720-law-178/tree/c73c4d43447fa023f00bf9b4403ffb401b2a6712) | 3 | 2 | 8 |
| [鉱山保安法](https://github.com/law-of-japan/19490516-law-70/tree/e5b00fe155816d1785d15bc566b2025ef9eaab55) | 2 | 4 | 0 |
| [電波法](https://github.com/law-of-japan/19500502-law-131/tree/5e6ae1c2c175bf0c3acc32b53243e7fc0f6be808) | 1 | 5 | 0 |
| [祝日法の改正法（昭和41年）](https://github.com/law-of-japan/19660625-act-86/tree/36daf57206ccec51e4b26b3383b72433d95754e1) | 1 | 0 | 5 |
| [祝日法の改正法（昭和48年）](https://github.com/law-of-japan/19730412-act-10/tree/2520cd0455806fe40b3900458ccdd216077d2b2d) | 1 | 0 | 5 |
| 合計 | 11 | 36 | 19 |

1版に配分すると官報3.27枚、御署名原本1.73枚、計5枚（13.51 MB）。官報は1枚平均3.81 MB、御署名原本は0.60 MB。版ごとの保存量には、正誤や施行日の確認に使った画像も含めた。鉱山保安法のように段階施行で同じ制定資料から2版を作ることもある。逆に民法は1版で19枚あり、民法を除くと全体で1版平均3.6枚になる。法令ごとに1版あたりの枚数を出すと2〜19枚で、中央値は5枚。

## 改正関係と画像の共有

各履歴の`relations`のうち`amends`を`from.id`ごとにまとめ、異なる改正先（履歴のRecord）を数えた。改正元3件のすべてで改正先は1件、2件以上は0件。全部改正の`totallyRevises`も含めると、改正先1件が4件になる。ここで分かるのは収録した関係だけで、整備法が多数の法令を改める場合の重複はまだ測れない。

改正元と改正先の間でも画像を共有している。鉱山保安法と労働省設置法で官報の第14・15コマ、祝日法と各改正法で御署名原本の昭和41年の3枚と昭和48年の2枚がそれぞれ一致した。異なる48枚のうち7枚（14.6%）を2か所で使い、残る41枚は1か所で使っている。延べ枚数に占める余分なコピーは7/55（12.7%）で、同じ頁でも符号化などでバイト列が違えば別に数える。

## 容量の比較と更新方法

| 原画像 | 各リポジトリの合計（バイト） | 共通1組（バイト） | 重複分（バイト） |
|---|---:|---:|---:|
| 官報 | 137,217,595 | 129,038,737 | 8,178,858 |
| 御署名原本 | 11,395,088 | 9,163,519 | 2,231,569 |
| 合計 | 148,612,683 | 138,202,256 | 10,410,427 |

各リポジトリにGitで置く場合の合計をG、共通1組をUとすると、重複率は(G−U)/G = 7.0%。共通アーカイブをnか所に複製した総量はn×Uで、同じ数だけGitも複製した場合との差はn×(G−U)。2組ずつなら20.82 MBを節約できる。Gitの圧縮や管理情報、過去の差し替え前の画像は含めていない。Gitでは削除後も過去のコミットが画像を保持する。

更新時は台帳と各リポジトリのコミットを固定し、上の表と改正関係を数え直す。今回は各コミットの`git ls-tree -r <SHA> -- docs/sources/`に載る`.jpg`だけを集めた（`goshomei-`で始まるものが御署名原本、残りが官報）。新しい形式が加わったり、Git LFSやGitの属性で保存時に内容を変換したりするなら、対象と分類と大きさの数え方を見直す。各ファイルの`git show <SHA>:<path>`が返す生のバイト列の長さを合計してGを、内容が同じファイル（Gitのblobのオブジェクト名が同じもの。今のリポジトリではSHA-1）は一度だけ加算してUを求める。

次のコマンドで、容量の表の枚数・G・Uと異なる画像の枚数を再現できる（Git 2.36以上とGit Bashなどのシェル）。版数と改正関係、どの画像をどの法令が共有するかは、各リポジトリの`history.yaml`と出力の`images.txt`（今回は55行）を見て数える。`list.txt`は上の表のリンク先で、更新時は書き換える。

```sh
cat > list.txt <<'LIST'
18960427-law-89 d2872ccd75bf3469e8bb2344feb3d3631aca240f
19470831-law-97 569b34531f4fd998bf1557c5606d727e7db1f964
19480720-law-178 c73c4d43447fa023f00bf9b4403ffb401b2a6712
19490516-law-70 e5b00fe155816d1785d15bc566b2025ef9eaab55
19500502-law-131 5e6ae1c2c175bf0c3acc32b53243e7fc0f6be808
19660625-act-86 36daf57206ccec51e4b26b3383b72433d95754e1
19730412-act-10 2520cd0455806fe40b3900458ccdd216077d2b2d
LIST
while read -r repo sha; do
  [ -d "$repo.git" ] || git clone -q --bare "https://github.com/law-of-japan/$repo" "$repo.git" </dev/null
  git -C "$repo.git" cat-file -e "$sha^{commit}" 2>/dev/null || git -C "$repo.git" fetch -q origin "$sha" </dev/null ||
    { echo "$repo $sha を取得できない" >&2; continue; }
  git -C "$repo.git" ls-tree -r --format='%(objectname) %(objectsize) %(path)' "$sha" -- docs/sources/ |
  while read -r blob size path; do
    case "$path" in *.jpg) ;; *) continue ;; esac
    case "${path##*/}" in goshomei-*) kind=御署名原本 ;; *) kind=官報 ;; esac
    echo "$kind $size $blob $repo $path"
  done
done < list.txt > images.txt
awk '{n[$1]++; g[$1]+=$2; if (!seen[$1, $3]++) {u[$1]+=$2; k[$1]++}}
  END {for (c in g) print c, n[c] "枚", "G=" g[c], "U=" u[c], "異なる" k[c] "枚"}' images.txt
```
