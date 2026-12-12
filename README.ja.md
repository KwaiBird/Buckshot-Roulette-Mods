# Buckshot Roulette – Item Placement Suggestions

[English](README.md)

バージョン 1.0

キーボードやコントローラーでケースからアイテムを引くと、空き枠に配置候補が表示されます。その枠で確定するか、別の空き枠に移動してから置けます。同種のアイテムがあれば横に並べられる枠を優先します。新しい種類では、後から同種を並べられるように隣も空いている枠を優先します。

マウスでは、ゲーム標準の操作で枠をクリックして置きます。マウスで引いた直後にキーボードへ切り替えた場合は、そのアイテムの枠を手動で選びます。次のアイテムで候補を表示するには、キーボードまたはコントローラーで引いてください。

## 動作環境と準備

- Steam Windows版 Buckshot Roulette、ビルドID `16736575`。通常モードと Double or Nothing のシングルプレイに対応します。
- Python 3.10以上。コマンドラインで `python` として実行できる状態にしてください。[Windows版Pythonのダウンロード](https://www.python.org/downloads/windows/)
- ゲームをインストールしたドライブに1 GB以上の空き容量。
- GodotModdingが配布する `ModLoader-Self-Setup_7.0.1-WIN.zip`。[Godot Mod Loader 7.0.1](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## 導入

1. ゲームを終了します。Steamライブラリで **Buckshot Roulette** を右クリックし、**［管理］→［ローカルファイルを閲覧］** を選びます。
2. Steamが開いたフォルダーに、Item Placement Suggestionsの配布用ZIPの中身を直接展開します。`Install-ItemPlacement.cmd` と `Buckshot Roulette_windows` フォルダーが同じ階層に並ぶようにします。 `ItemPlacement-Source` フォルダーも一緒に展開してください。導入時にこの中の3ファイルからローダー用のMod ZIPが自動生成されます。
3. `ModLoader-Self-Setup_7.0.1-WIN.zip` を展開せず、`Install-ItemPlacement.cmd` の隣に置きます。
4. `Install-ItemPlacement.cmd` をダブルクリックし、`Item Placement: install OK` と表示されるのを待ちます。
5. Steamの **［プレイ］** から起動します。再起動の案内が出たらゲームを終了し、Steamから起動し直します。シングルプレイでアイテムケースが出たら、キーボードまたはコントローラーでアイテムを引き、候補枠が表示されることを確認します。

## ソースから配布ZIPを作成する

Python 3.10以上で、リポジトリのルートから `python -B tools/package.py` を実行します。`out/BuckshotRoulette-Item-Placement-Suggestions-v1.0.zip` が生成されます。このZIPを使って上記の導入手順を進めてください。ゲーム本体とGodot Mod LoaderのZIPは導入時に用意します。

## 更新と撤去

ゲームを終了し、手順1でSteamが開いたフォルダーでPowerShellを開きます。更新する場合は、新しい配布ZIPの中身をすべて同じフォルダーに上書き展開してから、下表の更新コマンドを実行します。起動ファイルの隣に旧配布版の `BuckshotRouletteMod-ItemPlacement.zip` が残っていても使用しません。更新は同じMod IDと対応ビルドの範囲で行います。

| 操作 | コマンド |
| --- | --- |
| アイテム配置Modを更新 | `python -B .\install_item_placement.py update --game-root .` |
| アイテム配置Modを撤去し、ローダーと生成済みフックを保持 | `python -B .\install_item_placement.py remove --game-root .` |
| アイテム配置Modと、このスクリプトで導入したローダーを撤去 | `python -B .\install_item_placement.py uninstall --game-root .` |

他のModとローダーを共有している場合は `remove` を使ってください。撤去後、ゲームフォルダーに自分で置いた導入用ファイル、`ItemPlacement-Source` フォルダー、ZIPは削除できます。ゲーム本体のセーブとローカルログは保持されます。

## トラブルシューティング

Steamから再起動した後もModが動作しない場合は、`Check-ItemPlacement-Hooks.cmd` をダブルクリックします。初回起動でModに必要な2つのフックが生成されたかを調べる任意の診断です。Steamから初回起動を済ませてから実行してください。起動やアイテム配置で問題が起きた場合は、`%APPDATA%\Godot\app_userdata\Buckshot Roulette\logs\modloader.log` を確認できます。

## 開発と実機確認

開発にはOpenAI Codexを使用しました。アイテム配置Modの動作は、Mod作者が実際にゲームを起動して確認しました。

## 外部クレジット

- **Godot Mod Loader 7.0.1** はGodotModdingのコントリビューターによるCC0 1.0のローダーです。導入スクリプトは、対象ビルド向けにフック生成処理へ互換性のための補正を適用します。[GodotModdingのリリースと依存ZIP](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **JSON Schema Validator**（Sahedo）と **Godot RE Tools（GDRE）**（bruvzg）のライセンスはMITです。前者はローダーのメタデータ検証に使われ、後者はローダーに付属するツールです。導入時はGodot Mod Loader 7.0.1に付属する各ライセンス文書も保持されます。[両コンポーネントを含むローダーの配布元](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## ライセンス

Copyright 2026 KwaiBird

Item Placement Suggestionsには PolyForm Noncommercial License 1.0.0 が適用されます。利用条件は [LICENSE.txt](LICENSE.txt)、著作権表示は [NOTICE.txt](NOTICE.txt) を参照してください。

Buckshot Rouletteとゲーム内コンテンツの権利は、それぞれの権利者に帰属します。外部クレジットに記載したコンポーネントには、それぞれのライセンスが適用されます。
