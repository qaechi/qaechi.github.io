---
title: qaechi Foundation
og_title: qaechi — 근거 검증형 문서 추출 엔진
description: 근거가 붙는 문서 추출 오픈소스. 추출한 모든 값이 원문 인용과 페이지와 함께 반환됩니다. 라이브러리로 시작해 재개발 없이 Kafka 스택까지 확장할 수 있습니다.
hide: [navigation, toc]
---

<div class="qaechi-vhero" markdown>
<div class="qaechi-vhero__text" markdown>

# 값마다 출처가 붙어서 돌아옵니다

<p class="qaechi-say">qaechi는 "캐치"라고 읽습니다</p>

<p lang="ko">계약서, 청구서, 한글 공문을 넣으면 필요한 값을 뽑고, 값마다 원문 문장과 페이지를 붙여 돌려 드립니다. 영상은 qaechi로 만든 검수 앱을 실제로 쓰는 순서입니다.</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: 바로 시작하기 (Lite)](start.md){ .md-button .md-button--primary }
[스택 선정](stacks.md){ .md-button }
</div>

<p class="qaechi-free" markdown="span">모든 스택은 오픈소스로 무료입니다. 대규모 운영이나 기업 도입은 [도입 문의](enterprise.md#inquiry)로 연락해 주십시오.</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>
<figure class="qaechi-vhero__demo">
<div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com/documents/new</span></div><video class="qaechi-vhero__video" muted playsinline loop preload="auto" poster="../assets/home/demo_desktop_ko_poster.jpg" src="../assets/home/demo_desktop_ko.mp4" aria-label="검수 앱에서 문서를 올리면 값이 채워지고 값마다 원문 문장과 페이지가 표시되고 AI 평가 모델이 값을 원문과 대조해 근거 일치로 응답하며, 저장한 값을 나중에 금액과 조항 내용으로 검색해 원문을 열지 않고 근거와 함께 찾는 영상"></video></div>
<div class="qaechi-chapters" role="group" aria-label="영상 구간"><button type="button" data-i="0"><i><b></b></i>업로드</button><button type="button" data-i="1"><i><b></b></i>추출</button><button type="button" data-i="2"><i><b></b></i>AI 평가</button><button type="button" data-i="3"><i><b></b></i>근거 확인</button><button type="button" data-i="4"><i><b></b></i>빈칸</button><button type="button" data-i="5"><i><b></b></i>저장</button><button type="button" data-i="6"><i><b></b></i>검색</button></div>
<figcaption>qaechi API로 만든 검수 앱 예시입니다. 회사명, 금액, 문서 내용은 예시입니다.</figcaption>
</figure>
</div>

<div class="qaechi-feats">
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:208%;--l:-108%;--t:-22%"><video data-from="11" data-to="14" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ko.mp4" aria-hidden="true"></video></div><h3>누르면 원문이 표시됩니다</h3><p>값 옆의 page 3을 누르면 근거가 된 원문 문장이 값 바로 아래에 나타납니다.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:185%;--l:-90%;--t:-54%"><video data-from="14" data-to="17" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ko.mp4" aria-hidden="true"></video></div><h3>없으면 비워 둡니다</h3><p>문서에 적히지 않은 값은 추측하지 않고 "근거 없음"으로 남깁니다.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:178%;--l:-73%;--t:-44%"><video data-from="8.4" data-to="10" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ko.mp4" aria-hidden="true"></video></div><h3>AI가 한 번 더 채점합니다</h3><p>AI 평가 모델이 값을 원문과 대조해 근거가 맞는지 yes 또는 no로 답합니다. 원문 대조는 이와 별도로 규칙으로도 확인합니다.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:145%;--l:-27%;--t:-15%"><video data-from="19.8" data-to="20.8" muted playsinline preload="metadata" src="../assets/home/demo_desktop_ko.mp4" aria-hidden="true"></video></div><h3>근거와 함께 저장합니다</h3><p>승인한 값은 출처 문서와 페이지가 붙은 채로 업무 DB에 들어갑니다.</p></div>
</div>

<div class="qaechi-both">
<div class="qaechi-both__text"><h2 class="qaechi-both__title">PC에서도, 휴대폰에서도 같은 근거</h2><p lang="ko">결과 형식이 하나라서 어떤 화면을 만들어도 값마다 같은 문장과 페이지가 따라옵니다.</p><p class="qaechi-both__note">두 화면 모두 qaechi API로 만든 예시입니다.</p></div>
<div class="qaechi-both__devs"><div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com</span></div><video muted playsinline loop preload="metadata" poster="../assets/home/demo_desktop_ko_poster.jpg" src="../assets/home/demo_desktop_ko.mp4" aria-hidden="true"></video></div><div class="qaechi-phone"><video muted playsinline loop preload="metadata" poster="../assets/home/demo_mobile_ko_poster.jpg" src="../assets/home/demo_mobile_ko.mp4" aria-hidden="true"></video></div></div>
</div>

## 무료로 직접 운영하고, 규모가 커지면 함께합니다 { #plans }

<div class="qaechi-pricing" markdown="0">
<p class="qp-sub">모든 스택이 같은 API를 씁니다. 코드는 그대로, <mark>규모만 바뀝니다</mark>.</p>
<div class="qp-groups" aria-hidden="true"><div class="qp-group"><span class="qp-tag"><span>license</span><span>무료</span><span>Apache-2.0</span></span></div><div class="qp-group"><span class="qp-tag qp-tag--blue"><span>support</span><span>도입 문의</span></span></div></div>
<div class="qp-cards" role="radiogroup" aria-label="스택 선택">
<article class="qp-card" role="radio" aria-checked="false" aria-label="Library" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Library</h3><p class="qp-for">단일 Python 애플리케이션</p><div class="qp-price">무료</div><div class="qp-psub qp-psub--code">pip install</div><a class="qp-btn" href="stacks/#library">설치 방법</a><dl class="qp-facts"><div><dt>처리 규모</dt><dd>건별 처리</dd></div><div><dt>서버</dt><dd>기존 애플리케이션 서버</dd></div></dl><p class="qp-inc">포함 기능</p><ul class="qp-feat"><li>모든 값에 원문 인용과 페이지</li><li>애플리케이션 프로세스 안에서 동작</li><li>LLM 추출 선택 (llm extra)</li></ul></article>
<article class="qp-card is-pick" role="radio" aria-checked="true" aria-label="Lite" tabindex="0" data-default><span class="qp-badge">처음이라면 여기서</span><span class="qp-radio" aria-hidden="true"></span><h3>Lite</h3><p class="qp-for">팀 단위 업무, PoC, 사내 도구</p><div class="qp-price">무료</div><div class="qp-psub qp-psub--code">stacks/lite</div><a class="qp-btn" href="start/">바로 시작하기</a><dl class="qp-facts"><div><dt>처리 규모</dt><dd>일 수천 건</dd></div><div><dt>서버</dt><dd>소형 서버 1대</dd></div></dl><p class="qp-inc">Library의 모든 기능, 그리고</p><ul class="qp-feat"><li>언어 무관 HTTP API</li><li>작업 등록 후 백그라운드 처리</li><li>Grafana 대시보드 (처리 건수, p95 지연, 근거 확인 비율)</li><li>PostgreSQL, MySQL, MongoDB 저장 (선택)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Scale" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Scale</h3><p class="qp-for">다수 시스템 연계, 상시 대용량 처리</p><div class="qp-price">무료</div><div class="qp-psub qp-psub--code">stacks/scale</div><a class="qp-btn" href="stacks/#scale">구성 보기</a><dl class="qp-facts"><div><dt>처리 규모</dt><dd>일 수만 건 이상</dd></div><div><dt>서버</dt><dd>대형 서버 1대 또는 역할별 다중 서버</dd></div></dl><p class="qp-inc">Lite의 모든 기능, 그리고</p><ul class="qp-feat"><li>Kafka 기반 worker 병렬 처리</li><li>qaechi-sink로 운영 DB 자동 적재</li><li>멱등 처리, 재시도, dead-letter</li><li>pgvector 근거 벡터 저장 (선택)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Batch" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Batch</h3><p class="qp-for">대량 일괄 처리, 야간 적재</p><div class="qp-price">무료</div><div class="qp-psub qp-psub--code">qaechi-batch</div><a class="qp-btn" href="stacks/#batch">구성 보기</a><dl class="qp-facts"><div><dt>처리 규모</dt><dd>실행당 수십만 건</dd></div><div><dt>서버</dt><dd>다중 서버 (실행 시간 동안만)</dd></div></dl><p class="qp-inc">Scale의 모든 기능, 그리고</p><ul class="qp-feat"><li>매니페스트, 폴더 단위 일괄 제출</li><li>백프레셔와 오류 코드별 재시도</li><li>증분 처리, 실패 문서만 재처리</li><li>JSON, CSV, HTML 실행 리포트</li></ul></article>
<article class="qp-card qp-card--ent" role="radio" aria-checked="false" aria-label="Enterprise" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Enterprise</h3><p class="qp-for">핵심 업무 프로세스</p><div class="qp-price">맞춤 구성</div><div class="qp-psub">설계부터 운영까지</div><a class="qp-btn" href="enterprise/#inquiry">도입 문의</a><dl class="qp-facts"><div><dt>처리 규모</dt><dd>제한 없음</dd></div><div><dt>서버</dt><dd>고객사 플랫폼</dd></div></dl><p class="qp-inc">Scale 구성 위에</p><ul class="qp-feat"><li>업무 트랜잭션과 연계한 무손실 요청 처리</li><li>폐쇄망, 사내 LLM, 이미지 미러</li><li>Helm 기반 Kubernetes, worker 자동 확장</li><li>ERP, EDMS, RAG 플랫폼 연계</li><li>실제 문서 기준 용량 산정</li><li>아키텍처와 보안 검토, 장애 대응</li></ul></article>
</div>
<div class="qp-foot"><a class="qp-link" href="stacks/#requirements">스택별 최소 사양과 서버 배치 보기</a></div>
<button type="button" class="qp-toggle" aria-expanded="true" aria-controls="qp-compare">모든 스택 비교</button>
<div class="qp-tablewrap" id="qp-compare"><table class="qp-table">
<thead><tr><th></th><th data-col="0"><span class="qp-n">Library</span><span class="qp-p">무료</span><a href="stacks/#library">설치 방법</a></th><th data-col="1"><span class="qp-n">Lite</span><span class="qp-p">무료</span><a href="start/">바로 시작하기</a></th><th data-col="2"><span class="qp-n">Scale</span><span class="qp-p">무료</span><a href="stacks/#scale">구성 보기</a></th><th data-col="3"><span class="qp-n">Batch</span><span class="qp-p">무료</span><a href="stacks/#batch">구성 보기</a></th><th data-col="4" class="qp-ent"><span class="qp-n">Enterprise</span><span class="qp-p">맞춤 구성</span><a href="enterprise/#inquiry">도입 문의</a></th></tr></thead><tbody>
<tr class="qp-grp"><th colspan="6">개요</th></tr>
<tr><th>적용 대상</th><td data-col="0">단일 Python 애플리케이션</td><td data-col="1">팀 단위 업무, PoC, 사내 도구</td><td data-col="2">다수 시스템 연계, 상시 대용량 처리</td><td data-col="3">대량 일괄 처리, 야간 적재</td><td data-col="4" class="qp-ent">핵심 업무 프로세스</td></tr>
<tr><th>처리 규모</th><td data-col="0">건별 처리</td><td data-col="1">일 수천 건</td><td data-col="2">일 수만 건 이상</td><td data-col="3">실행당 수십만 건</td><td data-col="4" class="qp-ent">제한 없음</td></tr>
<tr><th>서버 구성</th><td data-col="0">기존 애플리케이션 서버</td><td data-col="1">소형 서버 1대</td><td data-col="2">대형 서버 1대 또는 역할별 다중 서버</td><td data-col="3">다중 서버 (실행 시간 동안만)</td><td data-col="4" class="qp-ent">고객사 플랫폼</td></tr>
<tr class="qp-grp"><th colspan="6">기능</th></tr>
<tr><th>원문 인용과 페이지</th><td data-col="0"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>HTTP API</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>처리 대시보드</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>결과 DB 저장</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1">선택</td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>Kafka worker 병렬 처리</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>운영 DB 자동 적재 (sink)</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>일괄 실행과 리포트</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2">선택</td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>업무 트랜잭션 무손실 연계</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr class="qp-grp"><th colspan="6">최소 사양 <small>(괄호는 권장)</small></th></tr>
<tr><th>컨테이너</th><td data-col="0">불필요</td><td data-col="1">Docker 27+, Compose v2</td><td data-col="2">Compose v2 또는 Kubernetes 1.30+</td><td data-col="3">Docker 또는 Kubernetes 1.30+</td><td data-col="4" class="qp-ent">Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td data-col="0">1 vCPU (2)</td><td data-col="1">2 vCPU (4)</td><td data-col="2">단일 서버 4 vCPU (8)</td><td data-col="3">구성 요소별</td><td data-col="4" class="qp-ent">구성 요소별</td></tr>
<tr><th>메모리</th><td data-col="0">1 GB (2)</td><td data-col="1">4 GB (8)</td><td data-col="2">단일 서버 8 GB (16)</td><td data-col="3">구성 요소별</td><td data-col="4" class="qp-ent">구성 요소별</td></tr>
<tr class="qp-grp"><th colspan="6">지원</th></tr>
<tr><th>문서, GitHub Discussions</th><td data-col="0"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>실제 문서 기준 용량 산정</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
<tr><th>기술 지원과 장애 대응</th><td data-col="0"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="미포함"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="포함"></span></td></tr>
</tbody></table></div>
<div class="qp-faq"><div><h4>회사 업무에 무료로 써도 됩니까?</h4><p>네. Library부터 Batch까지 모두 Apache-2.0 오픈소스이며, 회사 업무와 대량 처리에도 비용이 들지 않습니다.</p></div><div><h4>스택을 옮기면 코드를 고쳐야 합니까?</h4><p>아닙니다. 모든 스택이 같은 API와 같은 메시지 규격(qaechi-contracts)을 쓰므로 상위 스택으로 옮겨도 코드는 그대로입니다.</p></div><div><h4>엔터프라이즈 문의에는 무엇을 적어야 합니까?</h4><p>문서 유형, 처리 규모, 운영 환경을 적어 주시면 첫 회신에서 구성과 일정을 제안드립니다.</p></div></div>
</div>

### 이럴 때 문의해 주십시오 { #when-to-contact }

<div class="qaechi-when" markdown>

- 문서가 상시 대량으로 들어와 처리량과 서버 구성을 미리 산정해야 할 때
- ERP, 문서관리시스템 같은 기간 시스템과 연계해야 할 때
- 규제 대상 데이터를 다뤄 폐쇄망이나 사내 LLM으로 운영해야 할 때
- 운영 중 장애 대응과 기술 지원이 필요할 때

</div>

## 도입 효과

AI는 문서를 읽을 수 있지만, 어디서 읽었는지는 보여 주지 못합니다. qaechi는 **모든 값을 원문 인용과
페이지와 함께** 반환하고, 그 인용이 실제로 문서에 있는지 확인하며, 근거가 없으면 추측하지 않고 비워 둡니다.

- **모든 값에 근거**, 원문과 대조해 확인
- **정형이든 비정형이든** 하나의 엔진, 하나의 결과 형식
- Python 라이브러리부터 Kafka worker 풀까지 **API 하나**
- **자체 인프라**: 운영 DB, 자체 클라우드, 자체 모델, Apache-2.0

[도입 효과 자세히 보기](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi 스택">
<img src="../assets/concept/qaechi-stack-library-ko.svg" alt="qaechi Library: 업무 앱이 qaechi-parser를 Python 라이브러리로 불러오고, 추출한 모든 값이 근거 검증을 거쳐 검증된 값만 RAG 인덱스와 업무 DB에 적재됩니다" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python 라이브러리">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-ko.svg" alt="qaechi Lite: 서버 1대에 parser API와 대시보드가 추가되어 업무 앱이 API로 추출을 요청합니다" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="서버 1대 운영">
<img src="../assets/concept/qaechi-stack-scale-ko.svg" alt="qaechi Scale: Kafka, parser workers, qaechi-sink가 추가되어 대용량을 상시 처리하고, sink가 업무 DB와 RAG 인덱스에 적재합니다" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="대규모 상시 처리">
<img src="../assets/concept/qaechi-stack-batch-ko.svg" alt="qaechi Batch: qaechi-batch가 문서 보관소 전체나 크롤링한 웹 페이지를 Kafka로 발행하고 실행마다 리포트를 생성하며, qaechi-sink는 Parquet 데이터 레이크에도 적재합니다" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="문서 아카이브 일괄 처리">
<img src="../assets/concept/qaechi-stack-enterprise-ko.svg" alt="qaechi Enterprise: 업무 트랜잭션과 함께 commit된 파싱 요청이 CDC relay를 거쳐 유실 없이 Kafka로 전달되고, Kubernetes에서 자동 확장되는 parser workers가 사내 LLM을 사용합니다. 세부 설정은 표시하지 않습니다" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="트랜잭션 연계 대규모 처리">
</div>
<!-- overview:end -->

## 재개발 없는 단계적 확장

모든 스택이 같은 API와 메시지 스키마를 사용하므로, 상위 스택으로의 확장은 설정 변경만으로 끝나며 재개발이 필요 없습니다.

<div class="qaechi-stack-table qaechi-keep-words" markdown>

| 스택 | 적용 대상 | 구성 요소 | 지원 |
|---|---|---|---|
| [Library](stacks.md#library) | 단일 Python 애플리케이션 | 없음: `pip install qaechi-parser` | 무료, 커뮤니티 |
| [Lite](stacks.md#lite) | 팀 단위, 일 수천 건 규모 | 소형 서버 1대에 파서 서비스와 대시보드 | 무료, 커뮤니티 |
| [Scale](stacks.md#scale) | 여러 시스템, 상시 대용량 | API, worker, Kafka, 운영 DB, sink | 무료, 커뮤니티 |
| [Batch](stacks.md#batch) | 문서 아카이브 일괄 처리(일회성 또는 야간 배치) | Scale에 batch coordinator와 객체 저장소 | 무료, 커뮤니티 |
| [Enterprise](enterprise.md) | 핵심 업무 프로세스, 규제 대상 데이터 | Scale에 무손실 업무 연계, 사내 LLM, Kubernetes | 도입 상담 |

</div>

스택별 최소 사양(CPU, 메모리, 디스크, OS, Python 버전): [스택 선정](stacks.md#requirements).

## 문서 처리 흐름

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  A["업무 애플리케이션<br/>문서 요청"] --> B["qaechi-parser<br/>파싱 및 추출"]
  B --> C["값마다<br/>인용과 페이지"]
  C --> D{"검수 또는<br/>승인"}
  D --> E["운영 DB,<br/>ERP, RAG 색인"]
```

</div>

파서는 **추출 결과를 제안**하고, 최종 결정은 업무 애플리케이션이 합니다. 근거가 없는 값은 추정하지 않고
빈 값으로 반환합니다. [아키텍처](how-it-works.md)

## 자주 묻는 질문 { #faq }

??? question "정말 무료인가요? 회사 업무에 써도 되나요?"

    네. 모든 스택은 오픈소스이며 회사 업무와 상업적 용도에도 비용 없이 쓸 수 있습니다. 처리량이나 사용자 수에 따른 라이선스 제한도 없습니다.

??? question "기술 지원은 어떻게 받나요?"

    직접 운영할 때는 문서와 [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions), [Issues](https://github.com/qaechi/qaechi-parser/issues)로 지원합니다. 구축, 운영 지원과 장애 대응이 필요하면 [도입 문의](enterprise.md#inquiry)를 남겨 주십시오.

??? question "언제 도입 문의를 하면 좋습니까?"

    처음에는 Lite로 직접 시작하셔도 됩니다. [이럴 때 문의해 주십시오](#when-to-contact)에 해당하는 상황이 생기면 그때 연락해 주십시오. 같은 API를 그대로 쓰므로 재개발 없이 확장합니다.

## 프로젝트

| 저장소 | 역할 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 추출 엔진: 라이브러리, CLI, HTTP 서비스, Kafka worker. PDF, PPTX, XLSX, DOCX, HWPX(한글), HTML, CSV를 읽고, OCR을 켜면 스캔 문서와 이미지도 읽습니다. 값마다 `quote`와 `page`를 함께 반환. [문서](https://qaechi.github.io/qaechi-parser/latest/ko/), [PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md) | 즉시 배포 가능한 Lite, Scale 스택. Kafka, pgvector 확장을 포함한 PostgreSQL, Redis, Grafana, 선택형 SeaweedFS 데이터 레이크, 보안 스캔, 부하 테스트. 릴리스마다 검증된 버전 조합을 고정 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink/blob/main/README.ko.md) | 완료된 작업의 값과 근거를 PostgreSQL, Supabase, MySQL, MongoDB, webhook, S3의 Parquet 파일로 적재. RAG용 근거 벡터를 pgvector에 적재하고 OpenTelemetry 지표를 노출, [PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch/blob/main/README.ko.md) | 문서 아카이브 일괄 추출: 실행(run)별 처리율 제어, 재시도, 리포트를 담당하는 coordinator와, 스크립트나 Airflow에서 실행을 트리거하는 클라이언트와 CLI, 웹 페이지를 크롤링해 실행으로 넘기는 크롤러, [PyPI](https://pypi.org/project/qaechi-batch/), [Batch 스택](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts/blob/main/README.ko.md) | 모든 모듈이 공유하는 메시지와 API 스키마(Python 모델, JSON Schema) |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | Java 17 이상용 라이브러리: 계약 레코드, 파서 HTTP 클라이언트, 트랜잭셔널 아웃박스와 각각의 Spring Boot 스타터. BOM 하나로 버전을 맞춤, [Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 업무 데이터 변경과 파싱 요청을 하나의 트랜잭션으로 저장(PostgreSQL, MySQL)해 Kafka로 가는 도중 요청이 사라지지 않게 함. Java 아웃박스와 같은 테이블을 사용, [PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-security](https://github.com/qaechi/qaechi-security/blob/main/README.ko.md) | 한국어와 영어 문서에서 주민등록번호, 카드번호, 키 같은 값을 찾아 저장 전에 가리거나 모델 호출에서 뺌. 의존성과 네트워크 호출 없음, [PyPI](https://pypi.org/project/qaechi-security/) |
| [qaechi-eval](https://github.com/qaechi/qaechi-eval/blob/main/README.ko.md) | 내 문서의 추출 결과를 정답지와 비교해 채점하고, 모델을 바꾼 뒤 달라진 필드를 보여 줌. 값 하나씩 모델이 판정하는 기능은 실험 단계, [PyPI](https://pypi.org/project/qaechi-eval/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples/blob/main/README.ko.md) | Python, Node.js, TypeScript, Java 샘플 애플리케이션과 qaechi-batch를 스케줄 실행하는 Airflow DAG(사이트 크롤링 DAG 포함) |

## 문의처

- 질문과 제안: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 버그 리포트와 기능 요청: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 보안 취약점: [비공개 제보](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 짧은 영상과 새 글: [Instagram](https://www.instagram.com/legacyadaptor/), [Threads](https://www.threads.com/@legacyadaptor) (@legacyadaptor)
- 엔터프라이즈 도입 문의: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)

