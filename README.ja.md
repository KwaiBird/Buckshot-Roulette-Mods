# Buckshot Roulette – Item Placement Suggestions

[English](README.md)

バージョン 1.0.1

**同じ種類のアイテムをテーブル上でまとめやすくするModです。** キーボードやコントローラーでケースからアイテムを引くと、おすすめの空き枠に自動でカーソルが移ります。最終的な置き場所は自分で選べます。

同じアイテムがすでにあれば、その隣の空き枠を優先します。初めて引く種類なら、横に並んだ空き枠を探して片方を提案します。次に同じアイテムを引いたとき、隣に並べられるようにするためです。

## 操作方法

候補の枠に置くには、そのまま決定します。別の場所に置きたいときは、好きな空き枠へ移動してから決定してください。

マウスでは、ゲーム標準の操作で枠をクリックして置きます。マウスで引いた直後にキーボードへ切り替えた場合は、そのアイテムの枠を手動で選びます。次のアイテムで候補を表示するには、キーボードまたはコントローラーで引いてください。

## 導入前に

Steam Windows版（ビルドID `16736575`）のシングルプレイ用です。通常モードと Double or Nothing に対応しています。Python・BAT・専用インストーラーは不要です。

ゲームを終了し、Steamライブラリで **Buckshot Roulette → 管理 → ローカルファイルを閲覧** を開きます。ここがゲームフォルダーです。対応済みのGodot Mod Loader（GML）がある場合は「2. Modを入れる」へ進んでください。旧版が動作していれば更新は任意です。

## 1. GMLを初回設定する（新規導入時のみ）

1. [公式GML v7.0.1のAssets](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1) から `ModLoader-Self-Setup_7.0.1-WIN.zip` をダウンロードします。中の **`addons` フォルダーを展開**し、ゲームフォルダー直下の `Buckshot Roulette_windows` と同じ階層に置きます。
2. [公式の修正ファイル](https://github.com/GodotModding/godot-mod-loader/blob/751d4600d87f3fb0fd5f0269d087d0ae6806a3c7/addons/mod_loader/internal/mod_hook_preprocessor.gd) を **Download raw file** で保存し、今展開した `addons/mod_loader/internal/mod_hook_preprocessor.gd` を置き換えます。これはv7.0.1用の手順です。既存のGMLや `override.cfg` がある環境には上書きしないでください。
3. Steamの **プロパティ → 一般 → 起動オプション** で元の内容を控え、初回だけ次の1行を設定します。

```text
--script addons/mod_loader/mod_loader_setup.gd --setup-create-override-cfg --only-setup
```

4. Steamの **プレイ** を押し、自動終了を待ちます。**起動オプションを元に戻します**（元が空欄なら空欄にします）。ゲームフォルダーに `godot`、EXEの隣に `override.cfg` ができたことを確認します。手動編集は不要です。

## 2. Modを入れる

1. `Buckshot Roulette_windows` を開き、**`Buckshot Roulette.exe` の隣に `mods` フォルダーを新規作成**します。初回設定だけでは作成されない場合があります。すでにあればそのまま使います。
2. **Item Placement SuggestionsのZIPは展開せず**、そのまま `mods` に入れます。ファイル名は一例です。

```text
Buckshot Roulette/
├─ addons/mod_loader/
├─ godot/
└─ Buckshot Roulette_windows/
   ├─ Buckshot Roulette.exe
   ├─ override.cfg
   └─ mods/
      └─ BuckshotRouletteMod-ItemPlacement-1.0.1.zip
```

3. Steamの **プレイ** から起動します。GMLが `mod-hooks.zip` を生成し、再起動の案内が出たら画面に従って再起動します。
4. シングルプレイでキーボードかコントローラーを使ってケースからアイテムを引きます。空き枠に候補が表示され、別の空き枠に移動して決定すると、その枠に置ければ導入成功です。

## 更新と撤去

ゲームを終了し、`mods` 内のItem Placementの旧ZIPをゲームフォルダー外に退避します。更新する場合だけ新しいZIPを入れます。新旧を同時に置かず、他のModや共有のGML、`override.cfg`、`mod-hooks.zip` は残します。元に戻すには新しいZIPを取り出して旧ZIPを戻します。

## 困ったときは

- 起動してすぐ終了する場合は、初回用の起動オプションが残っていないか確認してください。
- 候補が出ない場合は、ZIPの場所と再起動を確認し、キーボードかコントローラーで引き直してください。
- `%APPDATA%\Godot\app_userdata\Buckshot Roulette\logs\modloader.log` に `Initializing -> BuckshotRouletteMod-ItemPlacement` があれば、GMLがModの初期化を開始しています。`res://mods-unpacked/` の探索エラーだけなら、ZIPを展開する必要はありません。

## 開発と実機確認

開発にはOpenAI Codexを使用しました。アイテム配置Modの動作は、Mod作者が実際にゲームを起動して確認しました。

## 外部クレジット

- **Godot Mod Loader 7.0.1** はGodotModdingのコントリビューターによるCC0 1.0のローダーです。GMLとフック生成用の修正ファイルは公式から別途取得します。[GodotModdingのリリースと依存ZIP](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **JSON Schema Validator**（Sahedo）と **Godot RE Tools（GDRE）**（bruvzg）のライセンスはMITです。前者はローダーのメタデータ検証に使われ、後者はローダーに付属するツールです。Godot Mod Loader 7.0.1に付属する各ライセンス文書も保持してください。[両コンポーネントを含むローダーの配布元](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## ライセンス

Copyright 2026 KwaiBird

Item Placement Suggestionsには PolyForm Noncommercial License 1.0.0 が適用されます。利用条件は [LICENSE.txt](LICENSE.txt)、著作権表示は [NOTICE.txt](NOTICE.txt) を参照してください。

Buckshot Rouletteとゲーム内コンテンツの権利は、それぞれの権利者に帰属します。外部クレジットに記載したコンポーネントには、それぞれのライセンスが適用されます。
