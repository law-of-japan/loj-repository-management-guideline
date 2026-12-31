# Law of Japan Project

このプロジェクトは、日本の法令が「いつ・どう・なぜ」変わったかを、原典にさかのぼって誰でも確かめられるようにするためのものです。誰のために何をめざし、何をしないか、どの法令から収録するかは、[LoJのめざすもの](docs/vision.md)にまとめています。ウェブサイトやGitHub組織・公式SNSで使うアイコンとヘッダー画像の正本は、[brand/](brand/README.md)に置いています。

## Contributing

このプロジェクトに参加するには、まず[CONTRIBUTING.md](CONTRIBUTING.md)をご一読ください。

[原典画像の容量と重複率](docs/source-image-estimate.md)に、保存方式を検討するための実測値をまとめています。保存方式は、[原典の画像等を保存するとき](docs/source-artifacts.md)で決めています。

## License

法律の条文を扱うという性質上、ライセンスはパブリックドメインとします。
但し、法令の条文を扱う以外の `loj-` から始まる名前のレポジトリについては別途個別のライセンスを付与します。

## 注意事項

- このプロジェクトでは、法令を転記する際、都合により、内容に影響しない範囲で表記のしかたを変更しているところがあります。縦書きで書かれた法令を横書き文書に書き換えるため、たとえば「左の各号」などとなっているところは見た目上の位置関係が左ではなくなります。
- 基礎データは原典の文字同一性を可能な限り保持し、旧字体・新字体・異体字の変換やUnicode正規化を行いません。[文字保存方針](CONTRIBUTING.md#文字保存方針)を参照してください。従来の方針で変換された既存データは原典との再照合を要します。

## 免責事項

このプロジェクトでは、各法令を正確に転記することを心掛けていますが、原典ではありませんし、公式なものでもありません。そのため、このプロジェクトに含まれるあらゆる文書について、その利用に伴う責任を負うことはできません。最終的な確認は、政府の公式な資料をもって行ってください。なお、プロジェクトでは、更新時に各更新の根拠として政府の発表する法令ページのURLを記載するよう努めています。法令の正確性確認の際ご利用ください。

## GitHub Actions の依存の固定

ワークフローが使う Actions は、`.github/workflows/actions.lock` に記録したコミットで実行されます（[Workflow dependency lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles)、[loj-spec#249](https://github.com/law-of-japan/loj-spec/issues/249)）。このファイルは `gh actions-lock` が生成するもので、手で編集しません。

- 準備：`gh extension install github/gh-actions-lock`
- ワークフローを加えたとき、`uses:` を変えたとき：リポジトリの根で `gh actions-lock` を実行し、ワークフローと `actions.lock` の変更を同じPRに含めます。`@v4` のような参照は、`@v4.4.0` のような完全なタグに書き換わります。
- 記録したコミットを上流の新しいコミットへ進めるとき：`gh actions-lock --relock` を実行します。
- `--accept-moved` は、記録したコミットが上流から消えた理由を確かめるまで使いません。
- PRでは、`verify-lockfile` ワークフローが `gh actions-lock --verify` で食い違いを検査します。手元では、`gh actions-lock --verify-local` でネットワークを使わずに確かめられます。
- レビューでは、`actions.lock` の差分で、加わった・変わった依存の `commit` と出所（`owner_id`・`repo_id`）が意図したものかを確かめます。lockfile は意図しない変更を防ぐもので、依存が安全であることを保証するものではありません。
