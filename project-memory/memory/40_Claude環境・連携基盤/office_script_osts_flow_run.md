---
name: office_script_osts_flow_run
description: SharePoint置きの.ostsをPower AutomateのExcel「スクリプトの実行(RunScriptProdV2)」で呼ぶときの書式・scriptId・落とし穴。
metadata:
  type: reference
---
- .ostsのJSONキーは `parameterInfo`(単数)。中に version/originalParameterOrder/parameterSchema/**returnSchema**。`parametersInfo`(複数形)だと引数が認識されず ScriptParameters が enum[null] で保存拒否。値を文字列化したJSONで可(オブジェクト値は「invalid format」)。
- scriptId=ドライブアイテムID(01…)を素のまま。`ms-officescript%3A…`形式は不可。IDは SP `_api/v2.0/drive/root:/<path>?select=id`。ピッカー(listTree)の value と同じ。
- ScriptParametersの認識確認は connections/<excel接続>/listDynamicProperties(GetSingleScriptV2, itemValuePath=parameterInfo/parameterSchema)を直接叩くと速い(認証はエディタ通信から取得)。
- Office Scriptの固定行: ws.getFreezePanes().freezeRows(1)。
- アプリからFlowのExcel(Invoker)を使う場合、Studioのフロー行「…」→「最新の情報に更新」でアプリへ接続要件を反映。
- フローをAPIで更新: [[power_automate_flow_api_aicon]]。Studio座標クリックは不要だった。
- Power AppsのDownload()は、重い処理(約5秒超)の後に呼ぶとブラウザにブロックされる。作成→ボタン再押下でDownloadする2段階にする。
