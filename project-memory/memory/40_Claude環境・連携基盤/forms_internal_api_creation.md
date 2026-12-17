---
name: forms-internal-api-creation
description: Microsoft Formsをブラウザ内部API(formapi)で作成・読取・編集する手順。会社Mac共有ブラウザ9226、ID・ヘッダの扱い、設問JSON形式
metadata:
  type: reference
---
2026-11-11 AI活用第2回アンケートで確立。UI操作なしでフォームを作れる。
- 経路: 会社Mac共有ブラウザ9226に新規タブで forms.cloud.microsoft を開き、ページ自身が出すリクエスト(`light/forms?`)のヘッダをメモリ内で取り、同じページ内の fetch に流用(ヘッダ・トークンはファイル保存や出力しない。保存しようとして拒否された)。終わったらタブを閉じる。
- テナント/ユーザーID: URL `/formapi/api/{tenant}/users/{user}/…`(自分のIDはページのリクエストから確認)。
- 読取: `…/light/forms('{id}')?$expand=questions($expand=choices)`(DesignPageV2.aspx?id=… を開いて出るURLをそのまま使う)。第1回フォームの設問JSONはこれで取得し、文言・選択肢の実物確認と流用に使った。
- 作成: `POST …/forms` body {title,description,settings(JSON文字列),otherInfo(テーマ),type:'form'}→201でid。設問: `POST …/forms('{id}')/questions` body {id:'r'+uuid32hex(必須、rで始まる),type,title,subtitle,required,order,questionInfo(JSON文字列)}。Choice: questionInfo={Choices:[{Description}],ChoiceType:1単一/2複数,AllowOtherAnswer,OptionDisplayStyle:'ListAll',ChoiceRestrictionType:'None',ShowSubtitle:true}。TextField: {Multiline,…}。説明文は `PATCH …/forms('{id}')` {description}。
- settings: IsAnonymous:true=匿名(名前を記録しない)。第1回もこの設定で、海外の別テナントも回答できる。
- 未確認: 分岐(BranchInfo)、数値検証、共有URL発行。スクリプト=~/.local/share/claude-playwright/_forms_{get,create,addq,patch,view}.js
関連: [[browser_account_routing]] [[ai_survey_round2_plan_20261111]]
