---
title: qaechi Foundation
og_title: qaechi — 根拠検証型ドキュメント抽出エンジン
description: 根拠つきのドキュメント抽出オープンソース。抽出したすべての値が、原文の引用とページとともに返ります。ライブラリから始めて、アプリを書き直さずに Kafka スタックまで拡張できます。
hide: [navigation, toc]
---

<div class="qaechi-vhero" markdown>
<div class="qaechi-vhero__text" markdown>

# 値ごとに出典がついて返ります

<p class="qaechi-say">読み方は「キャッチー」</p>

<p lang="ja">契約書、請求書、韓国の公文書(HWPX)を入れると、必要な値を取り出し、値ごとに原文の文とページをつけて返します。動画は qaechi で作った確認アプリを、実際に使う順に見せています。</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: クイックスタート (Lite)](start.md){ .md-button .md-button--primary }
[スタック選定](stacks.md){ .md-button }
</div>

<p class="qaechi-free" markdown="span">すべてのスタックはオープンソースで無料です。大規模な運用や企業での導入は[導入のご相談](enterprise.md#inquiry)からご連絡ください。</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>
<figure class="qaechi-vhero__demo">
<div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com/documents/new</span></div><video class="qaechi-vhero__video" muted playsinline loop preload="auto" poster="../assets/home/demo_desktop_ja_poster.jpg" src="../assets/home/demo_desktop_ja.mp4" aria-label="確認アプリに文書をアップロードすると値が入って値ごとに原文の文とページが表示され、AI 評価モデルが値を原文と照合して根拠と一致と応答し、保存した値をあとで金額と条項の内容で検索し、原文を開かずに根拠とともに見つける動画"></video></div>
<div class="qaechi-chapters" role="group" aria-label="動画の区間"><button type="button" data-i="0"><i><b></b></i>アップロード</button><button type="button" data-i="1"><i><b></b></i>抽出</button><button type="button" data-i="2"><i><b></b></i>AI 評価</button><button type="button" data-i="3"><i><b></b></i>根拠の確認</button><button type="button" data-i="4"><i><b></b></i>空欄</button><button type="button" data-i="5"><i><b></b></i>保存</button><button type="button" data-i="6"><i><b></b></i>検索</button></div>
<figcaption>qaechi API で作った確認アプリの例です。会社名、金額、文書の内容は例です。</figcaption>
</figure>
</div>

<div class="qaechi-feats">
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:208%;--l:-108%;--t:-22%"><video data-from="11" data-to="14" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ja.mp4" aria-hidden="true"></video></div><h3>押すと原文が表示されます</h3><p>値の横の page 3 を押すと、根拠になった原文の文が値のすぐ下に表示されます。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:185%;--l:-90%;--t:-54%"><video data-from="14" data-to="17" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ja.mp4" aria-hidden="true"></video></div><h3>なければ空欄にします</h3><p>文書に書かれていない値は推測せず、「根拠なし」として残します。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:178%;--l:-73%;--t:-44%"><video data-from="8.4" data-to="10" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ja.mp4" aria-hidden="true"></video></div><h3>AI がもう一度採点します</h3><p>AI 評価モデルが値を原文と照合し、根拠が合っているかを yes か no で返します。原文の照合はこれとは別に、ルールでも確認します。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:145%;--l:-27%;--t:-15%"><video data-from="19.8" data-to="20.8" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ja.mp4" aria-hidden="true"></video></div><h3>根拠ごと保存します</h3><p>承認した値は、出典の文書とページがついたまま業務 DB に入ります。</p></div>
</div>

<div class="qaechi-both">
<div class="qaechi-both__text"><h2 class="qaechi-both__title">PC でもスマートフォンでも同じ根拠</h2><p lang="ja">結果の形式がひとつなので、どんな画面を作っても、値ごとに同じ文とページがついてきます。</p><p class="qaechi-both__note">どちらの画面も qaechi API で作った例です。</p></div>
<div class="qaechi-both__devs"><div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com</span></div><video muted playsinline loop preload="metadata" poster="../assets/home/demo_desktop_ja_poster.jpg" src="../assets/home/demo_desktop_ja.mp4" aria-hidden="true"></video></div><div class="qaechi-phone"><video muted playsinline loop preload="metadata" poster="../assets/home/demo_mobile_ja_poster.jpg" src="../assets/home/demo_mobile_ja.mp4" aria-hidden="true"></video></div></div>
</div>

## 無料で自分で運用し、規模が大きくなったら一緒に { #plans }

<div class="qaechi-pricing" markdown="0">
<p class="qp-sub">すべてのスタックが同じ API を使います。コードはそのまま、<mark>規模だけが変わります</mark>。</p>
<div class="qp-groups" aria-hidden="true"><div class="qp-group"><span class="qp-tag"><span>license</span><span>無料</span><span>Apache-2.0</span></span></div><div class="qp-group"><span class="qp-tag qp-tag--blue"><span>support</span><span>導入のご相談</span></span></div></div>
<div class="qp-cards" role="radiogroup" aria-label="スタックの選択">
<article class="qp-card" role="radio" aria-checked="false" aria-label="Library" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Library</h3><p class="qp-for">単一の Python アプリケーション</p><div class="qp-price">無料</div><div class="qp-psub qp-psub--code">pip install</div><a class="qp-btn" href="stacks/#library">インストール方法</a><dl class="qp-facts"><div><dt>処理規模</dt><dd>都度処理</dd></div><div><dt>サーバー</dt><dd>既存のアプリケーションサーバー</dd></div></dl><p class="qp-inc">含まれる機能</p><ul class="qp-feat"><li>すべての値に原文の引用とページ</li><li>アプリケーションのプロセス内で動作</li><li>LLM 抽出は任意 (llm extra)</li></ul></article>
<article class="qp-card is-pick" role="radio" aria-checked="true" aria-label="Lite" tabindex="0" data-default><span class="qp-badge">はじめての方はここから</span><span class="qp-radio" aria-hidden="true"></span><h3>Lite</h3><p class="qp-for">チーム業務、PoC、社内ツール</p><div class="qp-price">無料</div><div class="qp-psub qp-psub--code">stacks/lite</div><a class="qp-btn" href="start/">クイックスタート</a><dl class="qp-facts"><div><dt>処理規模</dt><dd>1 日数千件</dd></div><div><dt>サーバー</dt><dd>小型サーバー 1 台</dd></div></dl><p class="qp-inc">Library のすべての機能に加えて</p><ul class="qp-feat"><li>言語を問わない HTTP API</li><li>ジョブ登録後にバックグラウンドで処理</li><li>Grafana ダッシュボード (処理件数、p95 遅延、根拠確認率)</li><li>PostgreSQL、MySQL、MongoDB に保存 (任意)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Scale" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Scale</h3><p class="qp-for">複数システム連携、常時大量処理</p><div class="qp-price">無料</div><div class="qp-psub qp-psub--code">stacks/scale</div><a class="qp-btn" href="stacks/#scale">構成を見る</a><dl class="qp-facts"><div><dt>処理規模</dt><dd>1 日数万件以上</dd></div><div><dt>サーバー</dt><dd>大型サーバー 1 台、または役割別の複数台</dd></div></dl><p class="qp-inc">Lite のすべての機能に加えて</p><ul class="qp-feat"><li>Kafka によるワーカーの並列処理</li><li>qaechi-sink で業務 DB へ自動取り込み</li><li>冪等処理、再試行、dead-letter</li><li>pgvector に根拠ベクトルを保存 (任意)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Batch" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Batch</h3><p class="qp-for">大量一括処理、夜間取り込み</p><div class="qp-price">無料</div><div class="qp-psub qp-psub--code">qaechi-batch</div><a class="qp-btn" href="stacks/#batch">構成を見る</a><dl class="qp-facts"><div><dt>処理規模</dt><dd>1 回数十万件</dd></div><div><dt>サーバー</dt><dd>複数台 (実行中のみ)</dd></div></dl><p class="qp-inc">Scale のすべての機能に加えて</p><ul class="qp-feat"><li>マニフェストやフォルダー単位で一括投入</li><li>バックプレッシャーとエラーコード別の再試行</li><li>増分処理、失敗した文書だけを再処理</li><li>JSON、CSV、HTML の実行レポート</li></ul></article>
<article class="qp-card qp-card--ent" role="radio" aria-checked="false" aria-label="Enterprise" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Enterprise</h3><p class="qp-for">基幹業務プロセス</p><div class="qp-price">個別構成</div><div class="qp-psub">設計から運用まで</div><a class="qp-btn" href="enterprise/#inquiry">導入のご相談</a><dl class="qp-facts"><div><dt>処理規模</dt><dd>制限なし</dd></div><div><dt>サーバー</dt><dd>自社基盤</dd></div></dl><p class="qp-inc">Scale 構成に加えて</p><ul class="qp-feat"><li>業務トランザクションと連携した欠損のないリクエスト処理</li><li>閉域網、社内 LLM、イメージミラー</li><li>Helm による Kubernetes 構成、ワーカーの自動拡張</li><li>ERP、EDMS、RAG 基盤との連携</li><li>実際の文書にもとづく容量の見積もり</li><li>アーキテクチャとセキュリティのレビュー、障害対応</li></ul></article>
</div>
<div class="qp-foot"><a class="qp-link" href="stacks/#requirements">スタック別の最小要件とサーバー配置を見る</a></div>
<button type="button" class="qp-toggle" aria-expanded="true" aria-controls="qp-compare">すべてのスタックを比較</button>
<div class="qp-tablewrap" id="qp-compare"><table class="qp-table">
<thead><tr><th></th><th data-col="0"><span class="qp-n">Library</span><span class="qp-p">無料</span><a href="stacks/#library">インストール方法</a></th><th data-col="1"><span class="qp-n">Lite</span><span class="qp-p">無料</span><a href="start/">クイックスタート</a></th><th data-col="2"><span class="qp-n">Scale</span><span class="qp-p">無料</span><a href="stacks/#scale">構成を見る</a></th><th data-col="3"><span class="qp-n">Batch</span><span class="qp-p">無料</span><a href="stacks/#batch">構成を見る</a></th><th data-col="4" class="qp-ent"><span class="qp-n">Enterprise</span><span class="qp-p">個別構成</span><a href="enterprise/#inquiry">導入のご相談</a></th></tr></thead><tbody>
<tr class="qp-grp"><th colspan="6">概要</th></tr>
<tr><th>適用対象</th><td data-col="0">単一の Python アプリケーション</td><td data-col="1">チーム業務、PoC、社内ツール</td><td data-col="2">複数システム連携、常時大量処理</td><td data-col="3">大量一括処理、夜間取り込み</td><td data-col="4" class="qp-ent">基幹業務プロセス</td></tr>
<tr><th>処理規模</th><td data-col="0">都度処理</td><td data-col="1">1 日数千件</td><td data-col="2">1 日数万件以上</td><td data-col="3">1 回数十万件</td><td data-col="4" class="qp-ent">制限なし</td></tr>
<tr><th>サーバー構成</th><td data-col="0">既存のアプリケーションサーバー</td><td data-col="1">小型サーバー 1 台</td><td data-col="2">大型サーバー 1 台、または役割別の複数台</td><td data-col="3">複数台 (実行中のみ)</td><td data-col="4" class="qp-ent">自社基盤</td></tr>
<tr class="qp-grp"><th colspan="6">機能</th></tr>
<tr><th>原文の引用とページ</th><td data-col="0"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>HTTP API</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>処理ダッシュボード</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>結果の DB 保存</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1">任意</td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>Kafka ワーカーの並列処理</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>業務 DB への自動取り込み (sink)</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>一括実行とレポート</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2">任意</td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>業務トランザクションとの欠損のない連携</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr class="qp-grp"><th colspan="6">最小要件 <small>(括弧内は推奨)</small></th></tr>
<tr><th>コンテナ</th><td data-col="0">不要</td><td data-col="1">Docker 27+、Compose v2</td><td data-col="2">Compose v2 または Kubernetes 1.30+</td><td data-col="3">Docker または Kubernetes 1.30+</td><td data-col="4" class="qp-ent">Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td data-col="0">1 vCPU (2)</td><td data-col="1">2 vCPU (4)</td><td data-col="2">単一サーバー 4 vCPU (8)</td><td data-col="3">コンポーネント別</td><td data-col="4" class="qp-ent">コンポーネント別</td></tr>
<tr><th>メモリ</th><td data-col="0">1 GB (2)</td><td data-col="1">4 GB (8)</td><td data-col="2">単一サーバー 8 GB (16)</td><td data-col="3">コンポーネント別</td><td data-col="4" class="qp-ent">コンポーネント別</td></tr>
<tr class="qp-grp"><th colspan="6">サポート</th></tr>
<tr><th>ドキュメント、GitHub Discussions</th><td data-col="0"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="含む"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>実際の文書にもとづく容量の見積もり</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
<tr><th>技術サポートと障害対応</th><td data-col="0"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="含まない"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="含む"></span></td></tr>
</tbody></table></div>
<div class="qp-faq"><div><h4>業務で無料で使えますか?</h4><p>はい。Library から Batch まで Apache-2.0 のオープンソースで、業務利用や大量処理でも費用はかかりません。</p></div><div><h4>スタックを移るとコードの修正が必要ですか?</h4><p>いいえ。すべてのスタックが同じ API と同じメッセージ規格 (qaechi-contracts) を使うため、上位のスタックに移ってもコードはそのままです。</p></div><div><h4>導入のご相談には何を書けばよいですか?</h4><p>文書の種類、処理規模、運用環境をお知らせいただければ、最初の返信で構成とスケジュールをご提案します。</p></div></div>
</div>

### こんなときはご相談ください { #when-to-contact }

<div class="qaechi-when" markdown>

- 文書が常時大量に届き、処理量とサーバー構成を事前に見積もる必要があるとき
- ERP や文書管理システムなどの基幹システムと連携するとき
- 規制対象のデータを扱い、閉域網や社内 LLM で運用する必要があるとき
- 運用中の障害対応と技術サポートが必要なとき

</div>

## 導入効果

AI はドキュメントを読めますが、どこを読んだのかは示せません。qaechi は**すべての値を原文の引用と
ページとともに**返し、その引用が本当に文書にあるかを確認し、根拠がなければ推測せずに空欄にします。

- **すべての値に根拠**、原文と照合して確認
- **定型でも非定型でも**、ひとつのエンジン、ひとつの結果形式
- Python ライブラリから Kafka ワーカープールまで**同じ API**
- **自社のインフラ**: 自社の DB、クラウド、モデル。Apache-2.0

[qaechi を選ぶ理由](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi スタック">
<img src="../assets/concept/qaechi-stack-library-ja.svg" alt="qaechi Library: 業務アプリが qaechi-parser を Python ライブラリとして読み込み、抽出したすべての値が根拠チェックを通り、確認できた値だけが RAG 索引と業務 DB に入ります" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python ライブラリ">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-ja.svg" alt="qaechi Lite: サーバー 1 台に parser API とダッシュボードが加わり、業務アプリは API で抽出を依頼します" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="サーバー 1 台で運用">
<img src="../assets/concept/qaechi-stack-scale-ja.svg" alt="qaechi Scale: Kafka、parser workers、qaechi-sink が加わって大量の処理を常時こなし、sink が業務 DB と RAG 索引に書き込みます" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="大規模な常時処理">
<img src="../assets/concept/qaechi-stack-batch-ja.svg" alt="qaechi Batch: qaechi-batch がアーカイブ全体やクロールした Web ページを Kafka に流して実行ごとにレポートを作り、qaechi-sink は Parquet のデータレイクにも書き込みます" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="アーカイブの一括処理">
<img src="../assets/concept/qaechi-stack-enterprise-ja.svg" alt="qaechi Enterprise: 業務トランザクションと一緒に commit された解析リクエストが CDC relay を通って欠けずに Kafka に届き、Kubernetes で自動スケールする parser workers が社内 LLM を使います。設定の詳細は表示しません" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="トランザクション連携の大規模処理">
</div>
<!-- overview:end -->

## 小さく始めて、書き直さずに拡張

どのスタックも同じ API と同じメッセージを使うので、上の段階への移行は設定の変更であり、作り直しでは
ありません。

<div class="qaechi-stack-table" markdown>

| スタック | 対象 | 動かすもの | サポート |
|---|---|---|---|
| [Library](stacks.md#library) | Python アプリ 1 つ | なし: `pip install qaechi-parser` | 無料、コミュニティ |
| [Lite](stacks.md#lite) | チーム、1 日数千件まで | 小さなサーバー 1 台でパーサーとダッシュボード | 無料、コミュニティ |
| [Scale](stacks.md#scale) | 複数システム、常時大量 | API、ワーカー、Kafka、自社 DB、sink | 無料、コミュニティ |
| [Batch](stacks.md#batch) | アーカイブ全体を一度に、または毎晩 | Scale に batch coordinator とオブジェクトストレージ | 無料、コミュニティ |
| [Enterprise](enterprise.md) | 基幹業務、規制データ | Scale に 欠損のない業務連携、社内 LLM、Kubernetes | 導入のご相談 |

</div>

スタックごとの最小 CPU、メモリ、ディスク、OS、Python のバージョン: [スタック選定](stacks.md#requirements)

## ドキュメントの流れ

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  A["アプリが<br/>文書を送る"] --> B["qaechi-parser が<br/>読んで抽出"]
  B --> C["値ごとに<br/>引用とページ"]
  C --> D{"確認または<br/>承認"}
  D --> E["自社 DB、<br/>ERP、RAG インデックス"]
```

</div>

パーサーは**提案**し、決めるのはアプリケーションです。根拠のない値は推測せず空欄で返します。
[アーキテクチャ](how-it-works.md)

## よくある質問 { #faq }

??? question "本当に無料ですか？業務で使えますか？"

    はい。すべてのスタックはオープンソースで、業務や商用でも無料で使えます。処理量や利用者数によるライセンス上の制限もありません。

??? question "サポートはどう受けられますか？"

    自分で運用する場合は、ドキュメントと [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)、[Issues](https://github.com/qaechi/qaechi-parser/issues) でサポートします。構築や運用の支援、障害対応が必要な場合は[導入のご相談](enterprise.md#inquiry)からご連絡ください。

??? question "いつ相談すればよいですか？"

    まずは Lite で自分で始めていただいてかまいません。[こんなときはご相談ください](#when-to-contact)に当てはまる状況になったらご連絡ください。同じ API のまま、書き直さずに拡張できます。

## プロジェクト

| リポジトリ | 役割 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 抽出エンジン: ライブラリ、CLI、HTTP サービス、Kafka ワーカー。PDF、PPTX、XLSX、DOCX、HWPX(韓国 Hancom Office)、HTML、CSV を読み、OCR を有効にするとスキャン文書と画像も読みます。値ごとに `quote` と `page` を返します。[ドキュメント](https://qaechi.github.io/qaechi-parser/)、[PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | すぐ動く Lite、Scale スタック。Kafka、pgvector 入りの PostgreSQL、Redis、Grafana、任意の SeaweedFS データレイク、セキュリティスキャン、負荷テスト。リリースごとに検証済みのバージョンの組み合わせ |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | 完了したジョブの値と根拠を PostgreSQL、Supabase、MySQL、MongoDB、webhook、S3 の Parquet ファイルに書き込み。RAG 用の根拠ベクトルを pgvector に書き、OpenTelemetry メトリクスを出力、[PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch) | アーカイブ全体の抽出: 実行ごとにペース調整、再試行、レポートを担う coordinator と、スクリプトや Airflow から実行を始めるクライアントと CLI、Web ページをクロールして実行に渡すクローラー、[PyPI](https://pypi.org/project/qaechi-batch/)、[Batch スタック](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | すべてのモジュールが使うメッセージと API のスキーマ(Python モデル、JSON Schema) |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | Java 17 以上向けライブラリ: 契約のレコード、パーサー HTTP クライアント、トランザクショナルアウトボックス、それぞれの Spring Boot スターター。BOM ひとつでバージョンをそろえます。[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 業務データの変更と解析リクエストを 1 つのトランザクションで保存 (PostgreSQL、MySQL) し、Kafka に届く前にリクエストが消えないようにします。Java のアウトボックスと同じテーブルを使います。[PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-security](https://github.com/qaechi/qaechi-security) | 韓国語と英語の文書から住民登録番号、カード番号、キーなどを見つけ、保存前に隠すか、モデル呼び出しから外します。依存関係とネットワーク通信はありません。[PyPI](https://pypi.org/project/qaechi-security/) |
| [qaechi-eval](https://github.com/qaechi/qaechi-eval) | 自分の文書の抽出結果を正解データと比べて採点し、モデルを変えた後に変わったフィールドを示します。値を 1 つずつモデルが判定する機能は実験段階です。[PyPI](https://pypi.org/project/qaechi-eval/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Python、Node.js、TypeScript、Java のサンプルアプリと、qaechi-batch を定期実行する Airflow DAG(サイトをクロールする DAG を含む) |

## 連絡先

- 質問とアイデア: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- バグと要望: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- セキュリティ: [非公開で報告](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 短い動画と新しい投稿: [Instagram](https://www.instagram.com/legacyadaptor/)、[Threads](https://www.threads.com/@legacyadaptor) (@legacyadaptor)
- エンタープライズ導入: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)
