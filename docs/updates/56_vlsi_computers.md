# 56장. VLSI 컴퓨터 (VLSI Computers)

- 원서: 56장, 368–373쪽 (1993년판)
- 상태: `기록 경신, 전제 바뀜`
- 한 줄 요약: 원서가 묘사한 3층 평면 실리콘·알루미늄·수천 소자 칩은 구리 다층 배선, High-k 금속 게이트, 3차원 GAA 트랜지스터, EUV 노광, 칩렛 패키징을 거쳐 단일 패키지 수천억~수조 트랜지스터 시대로 바뀌었다.

## 원서의 말

원서는 VLSI 칩의 물리 구조를 알루미늄 금속층(최상단), 폴리실리콘 게이트층(중간), 도핑된 단결정 실리콘 확산층(하단)의 3층 평면 기판과 그 사이의 이산화규소($\text{SiO}_2$) 절연막으로 설명한다(368–369쪽). 폴리실리콘 경로가 확산 경로를 가로지르면 평면 MOSFET 트랜지스터가 형성되며, 이를 조합해 인버터와 NAND 게이트를 구현한다(369–371쪽).

제조 공정과 규모에 대해 원서는 지름이 몇 센티미터이고 두께가 몇 밀리미터인 웨이퍼 위에 사진 마스크와 노광·식각으로 회로를 수백 개 복제하며, "각 회로는 폭이 몇 밀리미터에 불과하지만 **수천 개의 논리 소자(several thousand logic components)**를 담을 수 있다"고 기술한다(372쪽). 완성된 웨이퍼를 개별 칩으로 절단한 뒤 플라스틱 패키지에 접착하고 미세 전선(와이어 본딩)으로 외부 핀에 연결하는 것으로 공정을 마무리한다(373쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1997 | IBM이 원서(368, 373쪽)의 알루미늄 금속 배선을 대체하는 구리(Copper) 인터커넥트 공정(CMOS 7S)을 발표·상용화했다. 이후 첨단 로직 칩은 단일 금속층이 아닌 15층 이상의 다층 구리·코발트·루테늄 배선 스택으로 확장되었다. | [Wikipedia, Copper interconnects](https://en.wikipedia.org/wiki/Copper_interconnect) | 2차 출처 |
| 2000년대 초 | 웨이퍼 직경이 원서의 "몇 센티미터"(372쪽) 및 1990년대 200mm에서 **300mm(12인치)** 표준으로 전환되어 대량 양산 기반이 정착되었다. | [Wikipedia, Extreme ultraviolet lithography](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) | 2차 출처 |
| 2007 | Intel이 45nm 공정에 하프늄 기반 **High-k 절연막과 금속 게이트(HKMG)**를 도입하면서, 원서(368–370쪽)의 핵심 재료였던 이산화규소($\text{SiO}_2$) 게이트 절연막과 폴리실리콘 게이트 조합이 누설 전류 한계로 교체되었다. | [Wikipedia, High-κ dielectric](https://en.wikipedia.org/wiki/High-%CE%BA_dielectric) | 2차 출처 |
| 2011 | Intel이 22nm 공정에 3차원 **Tri-Gate(FinFET)** 트랜지스터를 양산 적용하면서, 원서(369–370쪽)가 그린 평면(planar) 채널 구조가 3차원 핀(fin) 구조로 전환되었다. | [Wikipedia, FinFET](https://en.wikipedia.org/wiki/FinFET) | 2차 출처 |
| 2019 | TSMC(N7+)와 삼성전자가 13.5nm 파장의 **극자외선(EUV) 리소그래피**를 7nm급 양산에 최초 도입하며 미세 회로의 광학 노광 한계를 돌파했다. | [Wikipedia, Extreme ultraviolet lithography](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) | 2차 출처 |
| 2022 | 삼성전자가 2022년 6월 30일 3nm 공정에서 채널 사면을 게이트로 감싸는 **GAA(Gate-All-Around) 나노시트(MBCFET)** 트랜지스터 양산을 세계 최초로 개시했다. | [Samsung Newsroom, 3nm GAA 생산 개시 (2022-06-30)](https://news.samsung.com/global/samsung-begins-chip-production-using-3nm-process-technology-with-gaa-architecture) | 원문 확인 |
| 2024 | 단일 칩·와이어 본딩(373쪽)의 한계를 넘는 초대규모 집적이 본격화되었다. NVIDIA는 듀얼 다이·2.5D 첨단 패키징으로 **2,080억 트랜지스터**를 집적한 Blackwell GPU(TSMC 4NP)를 발표했고, Cerebras는 300mm 웨이퍼 전체를 하나의 프로세서로 쓰는 5nm **4조 트랜지스터** WSE-3(90만 코어, 44GB 온칩 SRAM)를 공개했다. 같은 시기 ASML의 0.55 NA **High-NA EUV(TWINSCAN EXE:5000)** 장비가 초기 도입되었다. | [NVIDIA Newsroom, Blackwell 발표 (2024-03-18)](https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing), [Cerebras, WSE-3 발표 (2024)](https://www.cerebras.ai/press-release/cerebras-announces-third-generation-wafer-scale-engine), [ASML, TWINSCAN EXE:5000](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5000) | 원문 확인 |
| 2025 | Intel 18A(RibbonFET GAA + 후면 전력 공급 PowerVia)와 TSMC N2(2nm급 GAA 나노시트)가 양산 국면에 진입하며, 전력 배선을 웨이퍼 후면으로 분리하는 구조 변화가 시작되었다. | [Wikipedia, 2 nm process](https://en.wikipedia.org/wiki/2_nm_process) | 2차 출처 |
| 2026 | NVIDIA의 차세대 Vera Rubin 플랫폼이 공개·양산에 돌입했으며, Rubin GPU는 TSMC 3nm급 공정 기반 듀얼 컴퓨트 다이에 약 **3,360억 트랜지스터**를 집적했다. | [Wikipedia, Rubin (microarchitecture)](https://en.wikipedia.org/wiki/Rubin_(microarchitecture)) | 2차 출처 |

## 2026년 12월 현재

원서 56장이 설명한 "실리콘 위에 리소그래피로 트랜지스터 스위치를 새겨 논리 게이트를 구현한다"는 기본 원리는 변하지 않았다. 그러나 물리 구조·재료·집적도·패키징에 관한 원서의 전제는 사실상 전부 교체되었다. 알루미늄 배선은 다층 구리 배선으로, 이산화규소와 폴리실리콘은 High-k 절연막과 금속 게이트로, 평면 MOSFET은 FinFET을 거쳐 3차원 GAA 나노시트와 후면 전력 공급(BSPDN)으로 바뀌었다.

집적도 역시 원서가 경탄한 "수천 개 논리 소자"(372쪽)에서 2026년 현재 상용 AI GPU 단일 패키지 기준 3,360억 트랜지스터(Rubin), 웨이퍼 스케일 단일 엔진 기준 4조 트랜지스터(WSE-3)로 수억 배 이상 경신되었다. 또한 단일 모놀리식 다이를 플라스틱 패키지에 와이어 본딩하던 방식(373쪽) 대신, 여러 기능별 칩렛(chiplet)과 고대역폭 메모리(HBM)를 실리콘 인터포저와 하이브리드 본딩으로 결합하는 2.5D/3D 첨단 패키징이 미세공정 축소 둔화를 보완하는 핵심 축이 되었다.
