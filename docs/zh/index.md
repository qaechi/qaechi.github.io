---
title: qaechi Foundation
og_title: qaechi — 依据校验型文档抽取引擎
description: 带依据的文档抽取开源工具。抽取的每个值都附带原文引用和页码。从一个库开始，无需重写应用即可扩展到 Kafka 技术栈。
hide: [navigation, toc]
---

<div class="qaechi-vhero" markdown>
<div class="qaechi-vhero__text" markdown>

# 每个值都带着出处返回

<p class="qaechi-say">读作 "catchy"</p>

<p lang="zh">放入合同、发票或韩国公文(HWPX)，qaechi 会抽取所需的值，并为每个值附上原文句子和页码。视频按实际使用顺序展示一个用 qaechi 做的审核应用。</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: 快速开始（Lite）](start.md){ .md-button .md-button--primary }
[技术栈选型](stacks.md){ .md-button }
</div>

<p class="qaechi-free" markdown="span">所有技术栈均为开源，免费使用。需要大规模运行或在企业中部署时，请通过[部署咨询](enterprise.md#inquiry)联系我们。</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>
<figure class="qaechi-vhero__demo">
<div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com/documents/new</span></div><video class="qaechi-vhero__video" muted playsinline loop preload="auto" poster="../assets/home/demo_desktop_zh_poster.jpg" src="../assets/home/demo_desktop_zh.mp4" aria-label="在审核应用中上传文档后值被填入、每个值都显示原文句子和页码，AI 评估模型将值与原文核对并回答与依据一致，之后按金额和条款内容检索已保存的值，无需打开原文即可连同依据一起找到的视频"></video></div>
<div class="qaechi-chapters" role="group" aria-label="视频片段"><button type="button" data-i="0"><i><b></b></i>上传</button><button type="button" data-i="1"><i><b></b></i>抽取</button><button type="button" data-i="2"><i><b></b></i>AI 评估</button><button type="button" data-i="3"><i><b></b></i>核对依据</button><button type="button" data-i="4"><i><b></b></i>留空</button><button type="button" data-i="5"><i><b></b></i>保存</button><button type="button" data-i="6"><i><b></b></i>检索</button></div>
<figcaption>用 qaechi API 做的审核应用示例。公司名、金额和文档内容均为示例。</figcaption>
</figure>
</div>

<div class="qaechi-feats">
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:208%;--l:-108%;--t:-22%"><video data-from="11" data-to="14" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>点一下，原文就出现</h3><p>点值旁边的 page 3，作为依据的原文句子就会显示在该值下方。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:185%;--l:-90%;--t:-54%"><video data-from="14" data-to="17" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>没有依据就留空</h3><p>文档里没写的值不会被猜测，而是标为“无依据”留空。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:178%;--l:-73%;--t:-44%"><video data-from="8.4" data-to="10" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>AI 再评一次</h3><p>AI 评估模型把各个值与原文比对，用 yes 或 no 回答依据是否成立。原文比对另外还按规则检查一遍。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:145%;--l:-27%;--t:-15%"><video data-from="19.8" data-to="20.8" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>连同依据一起保存</h3><p>批准的值连同出处文档和页码一起写入业务数据库。</p></div>
</div>

<div class="qaechi-both">
<div class="qaechi-both__text"><h2 class="qaechi-both__title">电脑和手机上是同样的依据</h2><p lang="zh">结果只有一种格式，所以无论做什么界面，每个值都带着同样的句子和页码。</p><p class="qaechi-both__note">两个界面都是用 qaechi API 做的示例。</p></div>
<div class="qaechi-both__devs"><div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com</span></div><video muted playsinline loop preload="metadata" poster="../assets/home/demo_desktop_zh_poster.jpg" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><div class="qaechi-phone"><video muted playsinline loop preload="metadata" poster="../assets/home/demo_mobile_zh_poster.jpg" src="../assets/home/demo_mobile_zh.mp4" aria-hidden="true"></video></div></div>
</div>

## 免费自行运行，规模变大时我们一起 { #plans }

<div class="qaechi-pricing" markdown="0">
<p class="qp-sub">所有技术栈使用同一套 API。代码不变，<mark>只改变规模</mark>。</p>
<div class="qp-groups" aria-hidden="true"><div class="qp-group"><span class="qp-tag"><span>license</span><span>免费</span><span>Apache-2.0</span></span></div><div class="qp-group"><span class="qp-tag qp-tag--blue"><span>support</span><span>部署咨询</span></span></div></div>
<div class="qp-cards" role="radiogroup" aria-label="选择技术栈">
<article class="qp-card" role="radio" aria-checked="false" aria-label="Library" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Library</h3><p class="qp-for">单个 Python 应用</p><div class="qp-price">免费</div><div class="qp-psub qp-psub--code">pip install</div><a class="qp-btn" href="stacks/#library">安装方法</a><dl class="qp-facts"><div><dt>处理规模</dt><dd>按需逐份处理</dd></div><div><dt>服务器</dt><dd>现有应用服务器</dd></div></dl><p class="qp-inc">包含功能</p><ul class="qp-feat"><li>每个值都附原文引用和页码</li><li>在应用进程内运行</li><li>可选 LLM 抽取（llm extra）</li></ul></article>
<article class="qp-card is-pick" role="radio" aria-checked="true" aria-label="Lite" tabindex="0" data-default><span class="qp-badge">新用户从这里开始</span><span class="qp-radio" aria-hidden="true"></span><h3>Lite</h3><p class="qp-for">团队业务、PoC、内部工具</p><div class="qp-price">免费</div><div class="qp-psub qp-psub--code">stacks/lite</div><a class="qp-btn" href="start/">快速开始</a><dl class="qp-facts"><div><dt>处理规模</dt><dd>每天数千份</dd></div><div><dt>服务器</dt><dd>1 台小型服务器</dd></div></dl><p class="qp-inc">Library 的全部功能，另加</p><ul class="qp-feat"><li>与语言无关的 HTTP API</li><li>提交任务后在后台处理</li><li>Grafana 仪表盘（处理量、p95 延迟、依据确认率）</li><li>存储到 PostgreSQL、MySQL、MongoDB（可选）</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Scale" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Scale</h3><p class="qp-for">多系统对接、持续大批量处理</p><div class="qp-price">免费</div><div class="qp-psub qp-psub--code">stacks/scale</div><a class="qp-btn" href="stacks/#scale">查看配置</a><dl class="qp-facts"><div><dt>处理规模</dt><dd>每天数万份以上</dd></div><div><dt>服务器</dt><dd>1 台大型服务器，或按角色拆分多台</dd></div></dl><p class="qp-inc">Lite 的全部功能，另加</p><ul class="qp-feat"><li>基于 Kafka 的 worker 并行处理</li><li>通过 qaechi-sink 自动写入业务数据库</li><li>幂等处理、重试、dead-letter</li><li>在 pgvector 中保存依据向量（可选）</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Batch" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Batch</h3><p class="qp-for">大批量处理、夜间导入</p><div class="qp-price">免费</div><div class="qp-psub qp-psub--code">qaechi-batch</div><a class="qp-btn" href="stacks/#batch">查看配置</a><dl class="qp-facts"><div><dt>处理规模</dt><dd>每次数十万份</dd></div><div><dt>服务器</dt><dd>多台（仅运行期间）</dd></div></dl><p class="qp-inc">Scale 的全部功能，另加</p><ul class="qp-feat"><li>按清单或文件夹批量提交</li><li>背压控制，按错误码重试</li><li>增量处理，只重跑失败的文档</li><li>JSON、CSV、HTML 运行报告</li></ul></article>
<article class="qp-card qp-card--ent" role="radio" aria-checked="false" aria-label="Enterprise" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Enterprise</h3><p class="qp-for">核心业务流程</p><div class="qp-price">定制方案</div><div class="qp-psub">从设计到运维</div><a class="qp-btn" href="enterprise/#inquiry">部署咨询</a><dl class="qp-facts"><div><dt>处理规模</dt><dd>不限</dd></div><div><dt>服务器</dt><dd>客户自有平台</dd></div></dl><p class="qp-inc">在 Scale 配置之上</p><ul class="qp-feat"><li>与业务事务联动的零丢失请求处理</li><li>内网隔离、私有 LLM、镜像仓库镜像</li><li>基于 Helm 的 Kubernetes 部署，worker 自动扩缩</li><li>对接 ERP、EDMS、RAG 平台</li><li>基于真实文档的容量评估</li><li>架构与安全评审、故障响应</li></ul></article>
</div>
<div class="qp-foot"><a class="qp-link" href="stacks/#requirements">查看各技术栈的最低配置与服务器部署</a></div>
<button type="button" class="qp-toggle" aria-expanded="true" aria-controls="qp-compare">比较全部技术栈</button>
<div class="qp-tablewrap" id="qp-compare"><table class="qp-table">
<thead><tr><th></th><th data-col="0"><span class="qp-n">Library</span><span class="qp-p">免费</span><a href="stacks/#library">安装方法</a></th><th data-col="1"><span class="qp-n">Lite</span><span class="qp-p">免费</span><a href="start/">快速开始</a></th><th data-col="2"><span class="qp-n">Scale</span><span class="qp-p">免费</span><a href="stacks/#scale">查看配置</a></th><th data-col="3"><span class="qp-n">Batch</span><span class="qp-p">免费</span><a href="stacks/#batch">查看配置</a></th><th data-col="4" class="qp-ent"><span class="qp-n">Enterprise</span><span class="qp-p">定制方案</span><a href="enterprise/#inquiry">部署咨询</a></th></tr></thead><tbody>
<tr class="qp-grp"><th colspan="6">概览</th></tr>
<tr><th>适用场景</th><td data-col="0">单个 Python 应用</td><td data-col="1">团队业务、PoC、内部工具</td><td data-col="2">多系统对接、持续大批量处理</td><td data-col="3">大批量处理、夜间导入</td><td data-col="4" class="qp-ent">核心业务流程</td></tr>
<tr><th>处理规模</th><td data-col="0">按需逐份处理</td><td data-col="1">每天数千份</td><td data-col="2">每天数万份以上</td><td data-col="3">每次数十万份</td><td data-col="4" class="qp-ent">不限</td></tr>
<tr><th>服务器配置</th><td data-col="0">现有应用服务器</td><td data-col="1">1 台小型服务器</td><td data-col="2">1 台大型服务器，或按角色拆分多台</td><td data-col="3">多台（仅运行期间）</td><td data-col="4" class="qp-ent">客户自有平台</td></tr>
<tr class="qp-grp"><th colspan="6">功能</th></tr>
<tr><th>原文引用和页码</th><td data-col="0"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>HTTP API</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>处理仪表盘</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>结果存入数据库</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1">可选</td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>Kafka worker 并行处理</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>自动写入业务数据库（sink）</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>批量运行与报告</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2">可选</td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>与业务事务零丢失联动</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr class="qp-grp"><th colspan="6">最低配置 <small>（括号内为推荐）</small></th></tr>
<tr><th>容器</th><td data-col="0">不需要</td><td data-col="1">Docker 27+、Compose v2</td><td data-col="2">Compose v2 或 Kubernetes 1.30+</td><td data-col="3">Docker 或 Kubernetes 1.30+</td><td data-col="4" class="qp-ent">Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td data-col="0">1 vCPU (2)</td><td data-col="1">2 vCPU (4)</td><td data-col="2">单机 4 vCPU (8)</td><td data-col="3">按组件</td><td data-col="4" class="qp-ent">按组件</td></tr>
<tr><th>内存</th><td data-col="0">1 GB (2)</td><td data-col="1">4 GB (8)</td><td data-col="2">单机 8 GB (16)</td><td data-col="3">按组件</td><td data-col="4" class="qp-ent">按组件</td></tr>
<tr class="qp-grp"><th colspan="6">支持</th></tr>
<tr><th>文档、GitHub Discussions</th><td data-col="0"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>基于真实文档的容量评估</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
<tr><th>技术支持与故障响应</th><td data-col="0"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="不包含"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="包含"></span></td></tr>
</tbody></table></div>
<div class="qp-faq"><div><h4>可以免费用于公司业务吗？</h4><p>可以。从 Library 到 Batch 均为 Apache-2.0 开源，用于公司业务和大量处理也不收费。</p></div><div><h4>换到其他技术栈需要改代码吗？</h4><p>不需要。所有技术栈使用同一套 API 和消息规范（qaechi-contracts），升级到更高的技术栈代码也不变。</p></div><div><h4>部署咨询需要提供哪些信息？</h4><p>请告诉我们文档类型、处理规模和运行环境，我们会在首次回复中提出配置方案和时间安排。</p></div></div>
</div>

### 这些情况请联系我们 { #when-to-contact }

<div class="qaechi-when" markdown>

- 文档持续大量进入，需要提前评估处理量和服务器配置
- 需要与 ERP、文档管理系统等核心系统集成
- 处理受监管数据，需要在内网隔离环境或用私有 LLM 运行
- 运行中需要故障响应和技术支持

</div>

## 产品优势

AI 能读文档，却无法告诉你它读的是哪里。qaechi **为每个值返回原文引用和页码**，核对引用确实存在于
文档中，没有依据时宁可留空也不猜测。

- **每个值都有依据**，并与原文核对
- **结构化或非结构化**，同一个引擎、同一种结果格式
- 从 Python 库到 Kafka worker 池，**同一套 API**
- **你自己的基础设施**：你的数据库、云和模型，Apache-2.0

[为什么选择 qaechi](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi 技术栈">
<img src="../assets/concept/qaechi-stack-library-zh.svg" alt="qaechi Library：业务应用把 qaechi-parser 作为 Python 库调用，抽取的每个值都经过依据校验，只有已验证的值进入 RAG 索引和业务数据库" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python 库">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-zh.svg" alt="qaechi Lite：在一台服务器上增加 parser API 和仪表盘，业务应用通过 API 请求抽取" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="单台服务器运行">
<img src="../assets/concept/qaechi-stack-scale-zh.svg" alt="qaechi Scale：增加 Kafka、parser workers 和 qaechi-sink，持续处理大量文档，sink 写入业务数据库和 RAG 索引" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="大规模常态处理">
<img src="../assets/concept/qaechi-stack-batch-zh.svg" alt="qaechi Batch：qaechi-batch 把整个文档归档或抓取的网页送入 Kafka 并为每次运行生成报告，qaechi-sink 也写入 Parquet 数据湖" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="文档归档批量处理">
<img src="../assets/concept/qaechi-stack-enterprise-zh.svg" alt="qaechi Enterprise：与业务事务一起提交的解析请求经 CDC relay 无丢失地送达 Kafka，在 Kubernetes 上自动扩缩的 parser workers 使用内部 LLM；不显示具体配置" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="与事务联动的大规模处理">
</div>
<!-- overview:end -->

## 从小处开始，无需重写即可扩展

所有技术栈使用相同的 API 和消息，升级只是改配置，而不是重写。

<div class="qaechi-stack-table" markdown>

| 技术栈 | 适用 | 需要运行 | 支持 |
|---|---|---|---|
| [Library](stacks.md#library) | 一个 Python 应用 | 无：`pip install qaechi-parser` | 免费，社区 |
| [Lite](stacks.md#lite) | 团队，每天最多数千份 | 一台小服务器上的解析服务和仪表盘 | 免费，社区 |
| [Scale](stacks.md#scale) | 多个系统，持续大量 | API、worker、Kafka、你的数据库、sink | 免费，社区 |
| [Batch](stacks.md#batch) | 整个文档归档，一次性或每晚 | Scale 加上 batch coordinator 和对象存储 | 免费，社区 |
| [Enterprise](enterprise.md) | 核心业务，受监管数据 | Scale 加上 无丢失业务集成、私有 LLM、Kubernetes | 部署咨询 |

</div>

各技术栈的最低 CPU、内存、磁盘、操作系统和 Python 版本：[技术栈选型](stacks.md#requirements)

## 文档如何流转

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  A["你的应用<br/>发送文档"] --> B["qaechi-parser<br/>读取并抽取"]
  B --> C["每个值附带<br/>引用和页码"]
  C --> D{"审核或<br/>采纳"}
  D --> E["你的数据库、<br/>ERP 或 RAG 索引"]
```

</div>

解析器负责**提议**，由你的应用来决定。没有依据的值会留空返回，而不是被猜出来。
[系统架构](how-it-works.md)

## 常见问题 { #faq }

??? question "真的免费吗？可以用于公司业务吗？"

    可以。所有技术栈均为开源，用于公司业务和商业用途都免费。许可证对处理量和用户数没有限制。

??? question "如何获得支持？"

    自行运行时，可通过文档、[GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions) 和 [Issues](https://github.com/qaechi/qaechi-parser/issues) 获得支持。需要建设、运维支持或故障响应时，请通过[部署咨询](enterprise.md#inquiry)联系我们。

??? question "什么时候联系比较好？"

    可以先用 Lite 自行开始。出现[这些情况请联系我们](#when-to-contact)中的情况时再联系即可。沿用同一套 API，无需重写即可扩展。

## 项目

| 仓库 | 作用 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 抽取引擎：库、CLI、HTTP 服务、Kafka worker。读取 PDF、PPTX、XLSX、DOCX、HWPX（韩国 Hancom Office）、HTML、CSV，开启 OCR 后也能读取扫描件和图片。每个值都附带 `quote` 和 `page`。[文档](https://qaechi.github.io/qaechi-parser/)、[PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | 开箱即用的 Lite、Scale 技术栈。Kafka、带 pgvector 的 PostgreSQL、Redis、Grafana、可选的 SeaweedFS 数据湖、安全扫描、压测。每个版本都是一组经过测试的版本组合 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | 把已完成作业的值和依据写入 PostgreSQL、Supabase、MySQL、MongoDB、webhook 或 S3 中的 Parquet 文件；还把用于 RAG 的依据向量写入 pgvector，并输出 OpenTelemetry 指标、[PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch) | 对整个文档归档进行提取：负责每次运行的节奏控制、重试和报告的 coordinator，以及从脚本或 Airflow 启动运行的客户端和 CLI，以及把网页抓取后交给运行的爬虫、[PyPI](https://pypi.org/project/qaechi-batch/)、[Batch 技术栈](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | 所有模块共用的消息和 API 模式（Python 模型、JSON Schema） |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | 面向 Java 17 及以上的库：契约记录、解析器 HTTP 客户端、事务性 outbox，以及两者的 Spring Boot starter。一个 BOM 统一版本。[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 在同一事务中保存业务数据变更和解析请求（PostgreSQL、MySQL），请求不会在发往 Kafka 途中丢失。与 Java outbox 共用同一张表。[PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-security](https://github.com/qaechi/qaechi-security) | 在韩文和英文文本中查找居民登记号、卡号、密钥等，在保存前遮盖，或不让它们进入模型调用。无依赖，无网络调用。[PyPI](https://pypi.org/project/qaechi-security/) |
| [qaechi-eval](https://github.com/qaechi/qaechi-eval) | 把自己文档的抽取结果与标准答案对比评分，并列出更换模型后发生变化的字段。由模型逐个判定值的功能仍处于实验阶段。[PyPI](https://pypi.org/project/qaechi-eval/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Python、Node.js、TypeScript、Java 示例应用，以及按计划运行 qaechi-batch 的 Airflow DAG（包括抓取站点的 DAG） |

## 联系方式

- 问题和想法：[GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 缺陷和需求：[Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 安全：[私下报告](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 短视频和新帖子：[Instagram](https://www.instagram.com/legacyadaptor/)、[Threads](https://www.threads.com/@legacyadaptor)（@legacyadaptor）
- 企业采用：[ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)
