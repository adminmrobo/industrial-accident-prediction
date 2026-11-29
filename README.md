**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 산업재해 패널 데이터를 활용한 머신러닝 모델 — 모델 구성 및 성능 평가 방법 제안

> 재활 서비스 예측 연구실 · 제10회 산재보험패널 학술대회 포스터 발표 해설 (2024-05-17, 대한상공회의소 중회의실 A·B, 근로복지공단 근로복지연구원 주최)

산재보험패널 2,728명의 데이터로 "누가 재활 서비스를 이용할까"를 맞히는 머신러닝 모델 세 가지(KNN · 로지스틱 회귀 · 의사결정나무)를 만들고, 그 성적표를 바르게 읽는 법과 불균형 데이터 보완을 비전공 독자용 인터랙티브 해설 6장(중챕터 25개)으로 풀었습니다. 박사 · 조수 하루 · 초파리 연구원 · 주판봇이 진행하고, 인턴 시아 · 모아와 미공개 식구 X1~X3(가상 사례 카드)이 함께 나옵니다.

- 사이트: https://adminmrobo.github.io/industrial-accident-prediction/
- 분류: www.ahnboat.xyz 카탈로그 › **Articles & Presentations** › **학술대회 발표** › AI·데이터
- 저장소: https://github.com/adminmrobo/industrial-accident-prediction
- 함께 보기: [머신러닝 모델 도감](https://adminmrobo.github.io/machine_learning_model_atlas/) · [겸손한 로봇 연구실](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 원자료: 안상선, 「산업재해 패널 데이터를 활용한 머신러닝 모델 — 모델 구성 및 성능 평가 방법 제안」, 제10회 산재보험패널 학술대회 포스터 발표 자료 (2024-05-17, 29쪽)
- 데이터: 근로복지공단 [산재보험패널조사](https://www.pswci.or.kr) 2차 코호트 5차년도(pswci_05_wide)를 발표자가 가공한 분석용 파일

글 · 안상선 (www.ahnboat.xyz) · (주)M-Robo 대표

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 목차

| 장 | 파일 | 중챕터 |
|---|---|---|
| 목차 | `index.html` | 3줄 요약 · 등장인물 · 큰 그림 · 목차 · 원자료 |
| 1 왜 재활 서비스 이용을 예측하나 | `ch1_why.html` | 연구 목적(전화 N통 실험) · 규칙 vs 학습 · 학습/테스트 분할 · 여섯 단계 |
| 2 데이터 읽기 | `ch2_data.html` | 패널과 변수 68개 · 세 타깃과 이용률 · 상관관계 순위표(손계산) · 장해와 요양기간 |
| 3 세 가지 분류 모델 | `ch3_models.html` | KNN과 표준화 · 로지스틱 회귀와 기준선 0.5 · 의사결정나무(실제 깊이 3 나무) · 대결 |
| 4 성적표 읽기 | `ch4_score.html` | 혼동행렬 · 발표 성적표 아홉 개 · 정확도의 함정(84.07% = 찍기) · 기준선 옮기기 |
| 5 불균형 데이터와 보완 | `ch5_imbalance.html` | 불균형과 이상치 · 복제·SMOTE·가중치 · 다시 돌린 성적표 · 5겹 교차검증 |
| 6 직접 해 보기 · 현장에 옮기기 | `ch6_practice.html` | 실습 준비 · 코드 ① 발표 재현 · 코드 ② 보완과 기준선 · 현장 원칙 · 맺음과 로드맵 |

## 폴더

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 숫자 표시 원칙

발표 표·그림에서 옮긴 값은 "발표 자료 값", 같은 분석용 파일로 코드를 다시 돌린 값은 "코드 재현", 이 페이지가 설명을 위해 만든 값은 "설명용"으로 따로 표시했습니다.

- 같은 나누기(`random_state=42`)에서 KNN 아홉 개 지표는 발표 값과 소수 둘째 자리까지 같고, 상관관계 표도 같습니다. 로지스틱 회귀(수렴 경고)와 의사결정나무(무작위 갈림)는 한두 명 차이가 납니다.
- 발표 27쪽 그림의 직업재활 14.4% · 사회재활 23.4%는 분석용 파일로 센 15.9% · 17.9%와 다릅니다. 해설은 파일 값을 쓰고 차이를 2-2에 적었습니다.
- 발표 표의 "변수 65개"는 파일의 입력 변수 68개(ID·타깃 제외)와 다릅니다. 장해·경제활동 유형처럼 쪼갠 변수를 하나로 센 것으로 보입니다.
- 5장은 발표에 없는, 이 해설이 같은 데이터로 직접 해 본 검증입니다(표준화·가중치·SMOTE·교차검증).

## 데이터 이용

`data/data_set_total_02.csv`는 근로복지공단 [산재보험패널조사](https://www.pswci.or.kr) 2차 코호트 5차년도 자료(pswci_05_wide)를 발표자가 분석용으로 가공한 파일입니다. 산재보험패널은 **공공 개방데이터로 비상업적 이용이 가능**하며, 이 파일도 비상업적 목적(학습·연구·교육)으로만 쓰고 출처를 밝혀 주세요.

> 출처: 근로복지공단 근로복지연구원, 산재보험패널조사 2차 코호트 5차년도 (가공: 안상선)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 저작권

캐릭터 이름·설정·그림의 저작권은 안상선에게 있으며 허락 없이 쓸 수 없습니다.

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.

---

<a id="en"></a>

# Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method

> Rehab Service Prediction Lab · Poster presentation commentary for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, Korea Chamber of Commerce and Industry Meeting Rooms A·B, hosted by the Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare)

Using data from 2,728 people in the industrial accident insurance panel, this interactive six-chapter commentary (25 midchapters) for non-specialists builds three machine learning models (KNN, logistic regression, decision trees) that predict "who uses rehabilitation services," and explains how to read their report cards correctly and how to handle imbalanced data. Narrated by the Doctor, the assistant Haru, the Fruit Fly Researcher, and AbaBot, with Intern Sia, Moa, and the secret cast X1–X3 (hypothetical case cards) also appearing.

- Site: https://adminmrobo.github.io/industrial-accident-prediction/index.en.html
- Catalog: www.ahnboat.xyz catalog › **Articles & Presentations** › **Conference presentations** › AI·Data
- Repository: https://github.com/adminmrobo/industrial-accident-prediction
- See also: [Machine Learning Model Atlas](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Humble Robot Lab](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Source: Sangsun Ahn, "Machine learning models using industrial accident panel data — Proposal of a model-building and performance-evaluation method," poster presentation materials for the 10th Industrial Accident Insurance Panel Conference (2024-05-17, 29 pages)
- Data: [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), 2nd cohort, year 5 (pswci_05_wide), prepared by the presenter as an analysis file

Written by Sangsun Ahn (www.ahnboat.xyz) · CEO, M-Robo Inc.

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: On your first visit to the Korean page, if your browser language is supported, it moves you to that language version. If you open a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language version files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Contents

| Chapter | Files | Subchapter |
|---|---|---|
| Contents | `index.html` | 3-line summary · Cast · Big picture · Contents · Source data |
| 1 Why predict rehab service use? | `ch1_why.html` | Research aim (N phone-call experiment) · rules vs learning · train/test split · six steps |
| 2 Reading the data | `ch2_data.html` | The panel and 68 variables · three targets and usage rates · correlation ranking (by hand) · disability and recovery period |
| 3 Three classification models | `ch3_models.html` | KNN and standardization · logistic regression and the 0.5 baseline · decision tree (actual depth-3 tree) · showdown |
| 4 Reading the report card | `ch4_score.html` | Confusion matrix · nine poster report cards · the accuracy trap (84.07% = guessing) · moving the baseline |
| 5 Imbalanced data and correction | `ch5_imbalance.html` | Imbalance and outliers · duplication, SMOTE, weighting · the report card rerun · 5-fold cross-validation |
| 6 Hands-on · applying it in the field | `ch6_practice.html` | Preparing for practice · Code ① reproducing the poster · Code ② correction and baseline · field principles · wrap-up and roadmap |

## Folder

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Principles for number labels

Values taken from the poster's tables and figures are labeled "poster value," values from rerunning the code on the same analysis file are labeled "code reproduction," and values this page creates to explain are labeled separately as "illustrative."

- With the same split (`random_state=42`), the nine KNN metrics match the poster values to two decimal places, and the correlation table matches too. Logistic regression (convergence warnings) and the decision tree (random splits) differ by a person or two.
- The 14.4% vocational rehab and 23.4% social rehab in the poster's Figure 27 differ from the 15.9% and 17.9% counted from the analysis file. This commentary uses the file values and notes the difference in 2-2.
- The "65 variables" in the poster's table differ from the 68 input variables in the file (excluding ID and target). It appears the split-up variables such as disability and economic activity type were counted as one.
- Chapter 5 is a verification not in the poster, done by this commentary on the same data (standardization, weighting, SMOTE, cross-validation).

## Data use

`data/data_set_total_02.csv` is an analysis file prepared by the presenter from year 5 data (pswci_05_wide) of the 2nd cohort of the [Industrial Accident Insurance Panel Study](https://www.pswci.or.kr), run by the Korea Workers' Compensation & Welfare Service. The panel is **public open data usable for non-commercial purposes**, so please use this file only for non-commercial purposes (learning, research, education) and credit the source.

> Source: Korea Workers' Compensation & Welfare Service, Institute of Workers' Welfare, Industrial Accident Insurance Panel Study 2nd cohort, year 5 (processed by Sangsun Ahn)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Copyright

Copyright to the character names, settings, and illustrations belongs to Sangsun Ahn and may not be used without permission.

---

<a id="zh"></a>

# 利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案

> 再活服务预测实验室 · 第10届产灾保险面板学术大会海报发表解说（2024-05-17，大韩商工会议所中会议室A·B，勤劳福利公团勤劳福利研究院主办）

用产灾保险面板2,728人的数据，做出预测“谁会使用再活服务”的三种机器学习模型（KNN · 逻辑回归 · 决策树），并以面向非专业读者的交互式解说6章（25个中章）讲解如何正确读懂其成绩单以及补偿不平衡数据的方法。由博士 · 助手Haru · 果蝇研究员 · 算盘宝主持，实习生西娅 · 茉雅以及未公开的家人X1–X3（假想案例卡）也会登场。

- 网站：https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html
- 分类：www.ahnboat.xyz 目录 › **Articles & Presentations** › **学术大会发表** › AI·数据
- 仓库：https://github.com/adminmrobo/industrial-accident-prediction
- 延伸阅读：[机器学习模型图鉴](https://adminmrobo.github.io/machine_learning_model_atlas/) · [谦逊机器人实验室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原始资料：安相善，《利用产业灾害面板数据的机器学习模型——模型构成与性能评估方法提案》，第10届产灾保险面板学术大会海报发表资料（2024-05-17，29页）
- 数据：勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年（pswci_05_wide），由发表者加工的分析用文件

撰稿 · 安相善（www.ahnboat.xyz）· M-Robo 公司CEO

## 语言

本系列有韩语原版和6种外语版可以阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是支持的语言，会自动跳转到该语言版本。通过译文网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目录

| 章 | 文件 | 中章节 |
|---|---|---|
| 目录 | `index.html` | 3行摘要 · 登场人物 · 大局 · 目录 · 原始数据 |
| 1 为什么要预测再活服务使用 | `ch1_why.html` | 研究目的（电话N通实验）· 规则 vs 学习 · 学习/测试切分 · 六个步骤 |
| 2 读懂数据 | `ch2_data.html` | 面板与68个变量 · 三种目标与使用率 · 相关关系排行榜（手算）· 伤残与疗养期间 |
| 3 三种分类模型 | `ch3_models.html` | KNN与标准化 · 逻辑回归与基准0.5 · 决策树（实际深度3的树）· 对决 |
| 4 读懂成绩单 | `ch4_score.html` | 混淆矩阵 · 发表的九个成绩单 · 准确率的陷阱（84.07% = 乱猜）· 移动基准线 |
| 5 不平衡数据与补偿 | `ch5_imbalance.html` | 不平衡与异常值 · 复制·SMOTE·权重 · 重新运行的成绩单 · 5折交叉验证 |
| 6 亲手实践 · 落到现场 | `ch6_practice.html` | 实践准备 · 代码① 发表复现 · 代码② 补偿与基准线 · 现场原则 · 结语与路线图 |

## 文件夹

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字标示原则

从发表表格·图中取出的数值标为“发表资料值”，用同一分析文件重新运行代码得到的值标为“代码复现”，本页面为说明而生成的值标为“说明用”。

- 在相同的切分（`random_state=42`）下，KNN的九个指标与发表值精确到小数点后两位相同，相关关系表也相同。逻辑回归（收敛警告）和决策树（随机分裂）会有一两人的差异。
- 发表第27页图中的职业再活14.4%·社会再活23.4%，与用分析文件统计的15.9%·17.9%不同。解说采用文件中的值，并在2-2中记录了差异。
- 发表表中的“变量65个”与文件中的输入变量68个（不含ID·目标）不同。推测是把伤残、经济活动类型等拆分的变量合并计算的结果。
- 第5章是发表中没有的、本解说用同一数据亲自进行的验证（标准化·权重·SMOTE·交叉验证）。

## 数据使用

`data/data_set_total_02.csv` 是发表者将勤劳福利公团 [产灾保险面板调查](https://www.pswci.or.kr) 第2队列第5年数据（pswci_05_wide）加工为分析用的文件。产灾保险面板属于 **公共开放数据，可用于非商业用途**，本文件也仅可用于非商业目的（学习·研究·教育）并请注明出处。

> 出处：勤劳福利公团勤劳福利研究院，产灾保险面板调查第2队列第5年（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 版权

角色名称、设定及图画的版权归安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案

> 再活サービス予測研究室 · 第10回 産災保険パネル学術大会 ポスター発表解説（2024-05-17、大韓商工会議所 中会議室A·B、勤労福祉公団 勤労福祉研究院 主催）

産災保険パネルの2,728人のデータで「誰が再活サービスを利用するか」を当てる機械学習モデル3つ（KNN · ロジスティック回帰 · 決定木）を作り、その成績表を正しく読む方法と不均衡データの補正を、非専門家向けのインタラクティブ解説6章（中章25個）にまとめました。博士・助手のハル・ショウジョウバエ研究員・アバボットが進行し、インターンのシア・モア、未公開の仲間X1〜X3（仮想事例カード）も登場します。

- サイト：https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html
- 分類：www.ahnboat.xyz カタログ › **Articles & Presentations** › **学術大会発表** › AI·データ
- リポジトリ：https://github.com/adminmrobo/industrial-accident-prediction
- あわせて見る：[機械学習モデル図鑑](https://adminmrobo.github.io/machine_learning_model_atlas/) · [謙虚なロボット研究室](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- 原資料：安相善、「産業災害パネルデータを活用した機械学習モデル — モデル構成および性能評価方法の提案」、第10回 産災保険パネル学術大会 ポスター発表資料（2024-05-17、29ページ）
- データ：勤労福祉公団 [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度（pswci_05_wide）を発表者が加工した分析用ファイル

文 · 安相善（www.ahnboat.xyz） · (株)M-Robo 代表

## 言語

このシリーズは、韓国語の原本と外国語版6つで読むことができる。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選ぶ。選んだ言語はブラウザに記憶される。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版に移動する。翻訳版のアドレスで入った場合はそのまま開く。
- アドレスの末尾に `?lang=en` のように付ければ、その言語ですぐ開く。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## 目次

| 章 | ファイル | 中章 |
|---|---|---|
| 目次 | `index.html` | 3行要約 · 登場人物 · 全体像 · 目次 · 原データ |
| 1 なぜ再活サービスの利用を予測するのか | `ch1_why.html` | 研究の目的（電話N通の実験） · ルール vs 学習 · 学習/テストの分割 · 6段階 |
| 2 データを読む | `ch2_data.html` | パネルと変数68個 · 3つのターゲットと利用率 · 相関関係のランキング表（手計算） · 障害と療養期間 |
| 3 3つの分類モデル | `ch3_models.html` | KNNと標準化 · ロジスティック回帰と基準線0.5 · 決定木（実際の深さ3の木） · 対決 |
| 4 成績表を読む | `ch4_score.html` | 混同行列 · 発表の成績表9つ · 正解率の落とし穴（84.07% = 当てずっぽう） · 基準線を動かす |
| 5 不均衡データと補正 | `ch5_imbalance.html` | 不均衡と外れ値 · 複製・SMOTE・重み · やり直した成績表 · 5分割交差検証 |
| 6 実習と現場で直接やってみる | `ch6_practice.html` | 実習の準備 · コード① 発表の再現 · コード② 補正と基準線 · 現場の原則 · まとめとロードマップ |

## フォルダ

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## 数字の表示の原則

発表の表・図から写した値は「発表資料の値」、同じ分析用ファイルでコードを再実行した値は「コード再現」、このページが説明のために作った値は「説明用」として区別して示しました。

- 同じ分割（`random_state=42`）で、KNNの9つの指標は発表の値と小数第2位まで一致し、相関関係の表も一致します。ロジスティック回帰（収束警告）と決定木（ランダムな分岐）は1〜2人分の差が出ます。
- 発表の27ページの図にある職業再活14.4%・社会再活23.4%は、分析用ファイルで数えた15.9%・17.9%とは異なります。解説ではファイルの値を使い、差異は2-2に記しました。
- 発表の表にある「変数65個」は、ファイルの入力変数68個（ID・ターゲットを除く）とは一致しません。障害や経済活動の種類のように分けられた変数を一つにまとめて数えたものと思われます。
- 第5章は、発表にはない、この解説が同じデータで直接試した検証です（標準化・重み・SMOTE・交差検証）。

## データの利用

`data/data_set_total_02.csv` は、勤労福祉公団の [産災保険パネル調査](https://www.pswci.or.kr) 2次コホート5次年度データ（pswci_05_wide）を発表者が分析用に加工したファイルです。産災保険パネルは **公共の開放データで、非営利目的の利用が可能** です。このファイルも非営利目的（学習・研究・教育）にのみ使い、出典を明記してください。

> 出典：勤労福祉公団 勤労福祉研究院、産災保険パネル調査2次コホート5次年度（加工：安相善）

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## 著作権

キャラクターの名前・設定・絵の著作権は安相善にあり、許可なく使用することはできません。

---

<a id="uz"></a>

# Sanoat sugʻurtasi paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish

> Bashorat xizmatlari laboratoriyasi · 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti sharhi (2024-05-17, Koreya savdo-sanoat palatasi markaziy zal A·B, Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti tashkil etgan)

Sanoat baxtsiz hodisalari sug‘urtasi paneli 2 728 kishi ma’lumoti asosida "kim reabilitatsiya xizmatidan foydalanadi"ni taxmin qiluvchi uchta mashinali o‘rganish modeli (KNN · logistik regressiya · qaror daraxti) yaratilgan va ularning natijalarini to‘g‘ri o‘qish hamda nomutanosib ma’lumotni to‘ldirish usullari notexnik o‘quvchi uchun interaktiv sharhning olti bobida (25 kichik bob) tushuntirilgan. Doktor · yordamchi Haru · Meva pashshasi tadqiqotchisi · AbaBot olib boradi, Stajyor Sia va Moa hamda nashr etilmagan X1–X3 oila a’zolari (taxminiy holat kartalari) ham ishtirok etadi.

- Sayt: https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html
- Tasnif: www.ahnboat.xyz katalogi › **Articles & Presentations** › **Konferensiya taqdimotlari** › AI·maʼlumot
- Repozitoriy: https://github.com/adminmrobo/industrial-accident-prediction
- Shuningdek koʻring: [Mashinali oʻrganish modellari atlasi](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Kamtarin robot laboratoriyasi](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Asl maʼlumot: Ahn Sangsun, «Sanoat baxtsiz hodisalari paneli maʼlumotlari asosida mashinali oʻrganish modeli — model tuzilishi va natijalarni baholash usulini taklif qilish», 10-Sanoat sugʻurtasi paneli konferensiyasi postер taqdimoti materiali (2024-05-17, 29 bet)
- Maʼlumot: Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil (pswci_05_wide) — taqdimot muallifi tomonidan tahlil uchun qayta ishlangan fayl

Muallif · Ahn Sangsun (www.ahnboat.xyz) · M-Robo kompaniyasi rahbari

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻrilishi mumkin.

- Tanlash: sahifa eng yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili bilan kirilgan boʻlsa, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bevosita koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mundarija

| Bob | Fayllar | Kichik bob |
|---|---|---|
| Mundarija | `index.html` | 3 qatorlik xulosa · Qahramonlar · Katta manzara · Mundarija · Manba maʼlumot |
| 1 Nega reabilitatsiya xizmatidan foydalanishni bashorat qilamiz | `ch1_why.html` | Tadqiqot maqsadi (telefon N marta sinovi) · qoida va oʻrganish · oʻquv/sinov boʻlinishi · oltita bosqich |
| 2 Maʼlumotni oʻqish | `ch2_data.html` | Sugʻurta paneli va 68 ta oʻzgaruvchi · uchta maqsad va foydalanish darajasi · korrelyatsiya reytingi (qoʻlda hisob) · nogironlik va davolanish muddati |
| 3 Uchta tasniflash modeli | `ch3_models.html` | KNN va standartlashtirish · logistik regressiya va 0,5 asosiy chiziq · qaror daraxti (haqiqiy chuqurligi 3) · bellashuv |
| 4 Natija jadvalini oʻqish | `ch4_score.html` | Chalkashlik matritsasi · toʻqqiz natija jadvali · aniqlik tuzogʻi (84,07% = tasodifiy taxmin) · asosiy chiziqni surish |
| 5 Nomutanosib maʼlumot va toʻldirish | `ch5_imbalance.html` | Nomutanosiblik va chetga chiqqan qiymatlar · nusxalash · SMOTE · vazn · qayta ishlatilgan natija jadvali · 5 qismli kross-validatsiya |
| 6 Oʻzingiz sinab koʻring · amaliyotga joriy eting | `ch6_practice.html` | Amaliyotga tayyorgarlik · kod ① takror · kod ② toʻldirish va asosiy chiziq · amaliyot tamoyillari · yakun va yoʻl xaritasi |

## Papka

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Raqam belgilash tamoyili

Taqdimot jadvali va rasmidan olingan qiymatlar «taqdimot qiymati», xuddi shu tahlil faylida kodni qayta ishga tushirib olingan qiymatlar «kod takrori», sharh uchun bu sahifa yaratgan qiymatlar «tushuntirish uchun» deb alohida belgilangan.

- Xuddi shu boʻlinishda (`random_state=42`) KNN toʻqqiz koʻrsatkichi taqdimot qiymatlariga ikki kasr xonasigacha mos, korrelyatsiya jadvali ham mos. Logistik regressiya (yaqinlashish ogohlantirishi) va qaror daraxti (tasodifiy boʻlinish) bir-ikki kishiga farq qiladi.
- Taqdimot 27-bet rasmidagi kasbiy reabilitatsiya 14,4% · ijtimoiy reabilitatsiya 23,4% tahlil fayli bilan sanalgan 15,9% · 17,9% dan farq qiladi. Sharhda fayl qiymati ishlatilgan va farq 2-2 da yozilgan.
- Taqdimot jadvalidagi «65 ta oʻzgaruvchi» fayldagi 68 ta kirish oʻzgaruvchisidan (ID va maqsad chiqarilgan) farq qiladi. Nogironlik, iqtisodiy faollik turi kabi boʻlingan oʻzgaruvchilar bittaga sanalgan koʻrinadi.
- 5-bob taqdimotda yoʻq, bu sharh xuddi shu maʼlumotda oʻzi sinab koʻrgan tekshiruv (standartlashtirish · vazn · SMOTE · kross-validatsiya).

## Maʼlumotdan foydalanish

`data/data_set_total_02.csv` — Mehnat va farovonlik korporatsiyasi [Sanoat sugʻurtasi paneli tadqiqoti](https://www.pswci.or.kr) 2-kogorta 5-yil maʼlumoti (pswci_05_wide) asosida taqdimot muallifi tahlil uchun qayta ishlagan fayl. Sanoat sugʻurtasi paneli **ochiq davlat maʼlumoti boʻlib, tijorat boʻlmagan maqsadda foydalanish mumkin**; bu fayl ham faqat tijorat boʻlmagan maqsadda (oʻrganish, tadqiqot, taʼlim) ishlatilsin va manba koʻrsatilsin.

> Manba: Mehnat va farovonlik korporatsiyasi Mehnat farovonligi tadqiqot instituti, Sanoat sugʻurtasi paneli tadqiqoti 2-kogorta 5-yil (qayta ishlagan: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Mualliflik huquqi

Qahramonlar nomi, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga tegishli va ruxsatsiz ishlatilmaydi.

---

<a id="ru"></a>

# Модели машинного обучения на данных панели производственного травматизма — предложение по построению моделей и методу оценки качества

> Лаборатория прогнозирования услуг реабилитации · Разбор постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, Торгово-промышленная палата Кореи, средний конференц-зал A·B, организатор: Научно-исследовательский институт благосостояния работников Корейской службы по выплатам и благосостоянию работников)

По данным панели страхования от несчастных случаев на производстве (2 728 чел.) построены три модели машинного обучения (KNN, логистическая регрессия, дерево решений), которые предсказывают, «кто будет пользоваться реабилитацией». Их результаты и балансировку несбалансированных данных разобрано в интерактивном пособии из шести глав (25 подразделов) для читателей без специального образования. Ведут Доктор, ассистентка Хару, Исследователь-дрозофила и АбаБот; также появляются стажёрка Сия, Моа и засекреченные «Секрет X1–X3» (условные кейсы).

- Сайт: https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html
- Классификация: каталог www.ahnboat.xyz › **Articles & Presentations** › **Доклады на конференциях** › ИИ · данные
- Репозиторий: https://github.com/adminmrobo/industrial-accident-prediction
- Смотрите также: [Атлас моделей машинного обучения](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Лаборатория скромного робота](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Первоисточник: Ahn Sangsun, «Модель машинного обучения на панельных данных о производственных травмах — предложение по построению модели и методам оценки её качества», материалы постерного доклада на 10-й конференции Панели страхования от несчастных случаев на производстве (2024-05-17, 29 стр.)
- Данные: [панель страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия, пятый год второй когорты (pswci_05_wide), файл для анализа, подготовленный докладчиком

Автор · Ан Сансон (www.ahnboat.xyz) · генеральный директор M-Robo

## Язык

Эта серия доступна на корейском языке (оригинал) и в шести переводах.

- Как выбрать: в верхнем меню выберите язык 🌐 или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, страница откроется на нём. Если вы пришли по адресу перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Содержание

| Глава | Файлы | Подраздел |
|---|---|---|
| Содержание | `index.html` | Три строки · персонажи · общая картина · содержание · исходные данные |
| 1 Зачем предсказывать пользование реабилитацией | `ch1_why.html` | Цель исследования (эксперимент с N звонками) · правила против обучения · разбиение на обучающие и тестовые данные · шесть шагов |
| 2 Чтение данных | `ch2_data.html` | Панель и 68 признаков · три цели и доля пользователей · таблица корреляций (вручную) · инвалидность и срок лечения |
| 3 Три модели классификации | `ch3_models.html` | KNN и стандартизация · логистическая регрессия и порог 0,5 · дерево решений (реальное дерево глубины 3) · поединок |
| 4 Чтение оценок | `ch4_score.html` | Матрица ошибок · девять оценок из доклада · ловушка точности (84,07% = угадывание) · перенос порога |
| 5 Дисбаланс данных и исправление | `ch5_imbalance.html` | Дисбаланс и выбросы · копирование, SMOTE, веса · оценки после повторного запуска · кросс-валидация на 5 частях |
| 6 Практика и применение на месте | `ch6_practice.html` | Подготовка · код ① воспроизведение доклада · код ② исправление и порог · принципы для практики · заключение и дорожная карта |

## Папка

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Принцип обозначения цифр

Значения, взятые из таблиц и рисунков доклада, помечены как «значение из доклада», значения, полученные повторным запуском кода на том же файле, — как «воспроизведено кодом», а значения, созданные страницей для пояснения, — как «для пояснения».

- При том же разбиении (`random_state=42`) девять показателей KNN совпадают с докладом до второго знака после запятой, таблица корреляций тоже совпадает. У логистической регрессии (предупреждение о сходимости) и у дерева решений (случайный выбор разбиения) расхождение на один-два человека.
- Доля 14,4% (профессиональная реабилитация) и 23,4% (социальная реабилитация) на рисунке 27 доклада отличаются от 15,9% и 17,9%, посчитанных по файлу для анализа. В разборе используются значения файла, а различие описано в 2-2.
- «65 переменных» в таблице доклада отличаются от 68 входных признаков файла (без ID и цели). Вероятно, разбитые признаки вроде инвалидности или типа экономической активности были объединены в один.
- Глава 5 — проверка, которой нет в докладе и которую этот разбор провёл сам на тех же данных (стандартизация, веса, SMOTE, кросс-валидация).

## Использование данных

`data/data_set_total_02.csv` — файл, подготовленный докладчиком для анализа из данных пятого года второй когорты (pswci_05_wide) [панели страхования от производственного травматизма](https://www.pswci.or.kr) Корпорации трудового благополучия. Панель страхования **открыта для общественного использования в некоммерческих целях**, поэтому этот файл можно использовать только в некоммерческих целях (обучение, исследование, образование) с указанием источника.

> Источник: Институт трудового благополучия Корпорации трудового благополучия, панель страхования от производственного травматизма, вторая когорта, 5-й год (подготовка: Ан Сансон)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Авторское право

Авторские права на имена персонажей, сюжетные решения и рисунки принадлежат Ан Сансону; без разрешения использовать нельзя.

---

<a id="vi"></a>

# Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng

> Phòng nghiên cứu Dự đoán phục hồi · Giải thích poster trình bày Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, Phòng hội nghị A·B Phòng Thương mại và Công nghiệp Hàn Quốc, do Cục Bảo hiểm Phúc lợi lao động và Viện Nghiên cứu Phúc lợi lao động tổ chức)

Với dữ liệu của 2.728 người trong Bảo hiểm tai nạn lao động, chúng tôi xây dựng ba mô hình học máy đoán "ai sẽ sử dụng dịch vụ phục hồi" (KNN · hồi quy logistic · cây quyết định), và giải thích qua 6 chương (25 trung chương) dành cho độc giả không chuyên cách đọc đúng bảng điểm của chúng cũng như cách bù đắp dữ liệu mất cân bằng. Bài có tiến sĩ · trợ lý Haru · nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt, cùng thực tập sinh Sia · Moa và các thẻ ca giả định X1~X3 (thành viên bí mật) xuất hiện.

- Trang web: https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html
- Phân loại: www.ahnboat.xyz danh mục › **Articles & Presentations** › **Trình bày hội thảo** › AI·Dữ liệu
- Kho lưu trữ: https://github.com/adminmrobo/industrial-accident-prediction
- Xem thêm: [Sổ tay mô hình học máy](https://adminmrobo.github.io/machine_learning_model_atlas/) · [Phòng thí nghiệm robot khiêm tốn](https://adminmrobo.github.io/Reinforcement-Learning-lab_project_01/)
- Dữ liệu gốc: Ahn Sangsun, "Mô hình học máy sử dụng dữ liệu Bảo hiểm tai nạn lao động — Đề xuất cách xây dựng mô hình và đánh giá hiệu năng", tài liệu trình bày poster Hội thảo Bảo hiểm tai nạn lao động lần thứ 10 (17-05-2024, 29 trang)
- Dữ liệu: [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động, cohort 2 năm thứ 5 (pswci_05_wide), file phân tích do người trình bày xử lý

Biên soạn · Ahn Sangsun (www.ahnboat.xyz) · Giám đốc điều hành M-Robo

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc ở biểu ngữ 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì sẽ mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/industrial-accident-prediction/index.vi.html) |
<!-- /i18n:langtable -->

## Mục lục

| Chương | Tệp | Mục trung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt 3 dòng · nhân vật · bức tranh lớn · mục lục · dữ liệu gốc |
| 1 Vì sao dự đoán việc sử dụng dịch vụ phục hồi | `ch1_why.html` | Mục đích nghiên cứu (thí nghiệm N cuộc gọi) · quy tắc và học · chia dữ liệu học/kiểm tra · sáu bước |
| 2 Đọc dữ liệu | `ch2_data.html` | Bảo hiểm và 68 biến · ba mục tiêu và tỷ lệ sử dụng · bảng xếp hạng tương quan (tính tay) · thương tật và thời gian điều trị |
| 3 Ba mô hình phân loại | `ch3_models.html` | KNN và chuẩn hóa · logistic và vạch cơ sở 0.5 · cây quyết định (cây sâu 3 thực tế) · đối đầu |
| 4 Đọc bảng điểm | `ch4_score.html` | Ma trận nhầm lẫn · chín bảng điểm đã công bố · cái bẫy độ chính xác (84,07% = đoán bừa) · di chuyển vạch cơ sở |
| 5 Dữ liệu mất cân bằng và bù đắp | `ch5_imbalance.html` | Mất cân bằng và ngoại lai · nhân bản·SMOTE·trọng số · bảng điểm chạy lại · kiểm định chéo 5 lần |
| 6 Tự làm · đưa vào thực tế | `ch6_practice.html` | Chuẩn bị thực hành · code ① tái hiện bài trình bày · code ② bù đắp và đường cơ sở · nguyên tắc hiện trường · kết thúc và lộ trình |

## Thư mục

```
index.html, ch1~ch6 *.html   해설 페이지 (외부 라이브러리 없음, 글꼴만 외부)
data/                        분석용 데이터 data_set_total_02.csv (2,728행 × 72열, 공공 개방데이터 · 비상업적 이용)
code/                        재현 코드 두 개, 연습용 가짜 데이터 코드, 변수 짝 표, requirements.txt
img/                         표지 그림 자리 (cover_00~06.webp를 넣으면 대체 표지 대신 보임)
kg/{페이지}/                 지식 색인 원본 kg.json · refs.json · meta.json
docs/                        표지 지시문(Genspark용) · 이미지 명세서 · 검토 보고서(수포자 7원칙 + 페르소나 감사)
cover_manifest.json          표지·온톨로지 현황 (ahnboat_lab_cover_status가 매일 수집)
KG_new_ids.json              시리즈 등록부에 더할 새 개념 ID
```

## Nguyên tắc hiển thị số liệu

Giá trị lấy từ bảng và hình của bài trình bày được ghi là "Giá trị bài trình bày"; giá trị chạy lại code trên cùng file phân tích được ghi là "Tái hiện bằng code"; giá trị trang này tạo ra để giải thích được ghi riêng là "Minh họa".

- Với cùng cách chia (`random_state=42`), chín chỉ số KNN trùng với giá trị bài trình bày đến chữ số thập phân thứ hai, bảng tương quan cũng vậy. Hồi quy logistic (cảnh báo hội tụ) và cây quyết định (rẽ nhánh ngẫu nhiên) lệch khoảng một hai người.
- Tỷ lệ 14,4% phục hồi nghề nghiệp · 23,4% phục hồi xã hội trong hình trang 27 của bài trình bày khác với 15,9% · 17,9% đếm từ file phân tích. Phần giải thích dùng giá trị từ file và ghi chú sự khác biệt ở 2-2.
- "65 biến" trong bảng bài trình bày khác với 68 biến đầu vào của file (không tính ID và mục tiêu). Có vẻ như các biến được tách ra như thương tật hay loại hình hoạt động kinh tế đã được gộp lại thành một.
- Chương 5 là phần kiểm chứng không có trong bài trình bày, do chính giải thích này thực hiện trên cùng dữ liệu (chuẩn hóa·trọng số·SMOTE·kiểm định chéo).

## Sử dụng dữ liệu

`data/data_set_total_02.csv` là file phân tích do người trình bày xử lý từ dữ liệu năm thứ 5 cohort 2 của [Khảo sát Bảo hiểm tai nạn lao động](https://www.pswci.or.kr) của Cục Bảo hiểm Phúc lợi lao động (pswci_05_wide). Khảo sát Bảo hiểm tai nạn lao động là **dữ liệu mở công cộng, được phép sử dụng phi thương mại**; file này cũng chỉ dùng cho mục đích phi thương mại (học tập · nghiên cứu · giáo dục) và xin ghi rõ nguồn.

> Nguồn: Viện Nghiên cứu Phúc lợi lao động thuộc Cục Bảo hiểm Phúc lợi lao động, Khảo sát Bảo hiểm tai nạn lao động cohort 2 năm thứ 5 (xử lý: Ahn Sangsun)

```bash
pip install -r code/requirements.txt
python code/01_reproduce.py data/data_set_total_02.csv
python code/02_imbalance.py data/data_set_total_02.csv
```

## Bản quyền

Bản quyền tên nhân vật, thiết lập và hình vẽ thuộc về Ahn Sangsun; không được sử dụng khi chưa được cho phép.
