# 47장. 이미지 저장 (Storing Images)

- 원서: 47장, 315–320쪽 (1993년판)
- 상태: `진전`
- 한 줄 요약: 원서가 이진 정지 이미지 압축과 근사 도구로 소개한 쿼드트리 분할은 현대 비디오·정지영상 압축 표준(HEVC·AV1·VVC)의 핵심 블록 분할 구조와 3D 옥트리 압축으로 발전했다.

## 원서의 말

원서는 1970년대 초 등장한 쿼드트리(quadtree)를 $2^k \times 2^k$ 디지털 이진(흑백) 이미지를 네 사분면으로 재귀 분할해 저장하는 자료구조로 소개한다(315–316쪽). 균일한 흑·백 사분면을 단말 노드로 묶으면 저장 공간을 절약할 수 있어, 예시의 고양이 이미지가 41개 노드로 압축되며 "대부분의 응용 이미지에서 이런 저장 절약이 전형적"이라고 설명한다(317쪽).

또한 쿼드트리 위에서 90도 회전, 2배 단위 축소·확대, 하위 레벨 제거를 통한 저해상도 근사(다중 해상도 표현), 이웃 탐색과 연결 성분 찾기(의료 영상 특징 계수 등)를 직접 수행할 수 있음을 보인다(317–320쪽). 참고문헌으로는 Hanan Samet의 공간 자료구조 저서 두 권(1989)을 든다(320쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 2000 | ISO/IEC 15444-1(JPEG 2000)이 제정되었다. 원서 318쪽이 강조한 계층적 다중 해상도 근사 개념을 이진 쿼드트리 대신 이산 웨이브릿 변환(DWT)과 계층적 서브밴드 코딩(EBCOT)으로 일반화해 의료 영상(DICOM)·디지털 시네마 등에 채택되었다. | [Wikipedia, JPEG 2000](https://en.wikipedia.org/wiki/JPEG_2000) | 2차 출처 |
| 2012–2013 | ITU-T H.265 / ISO/IEC 23008-2(HEVC)가 표준화되었다. 기존 H.264의 고정 $16 \times 16$ 매크로블록을 폐기하고, 최대 $64 \times 64$ 크기의 코딩 트리 유닛(CTU)을 **쿼드트리**로 재귀 분할하는 구조를 국제 비디오 표준의 핵심으로 채택했다. | [Sullivan et al., *IEEE TCSVT* 22(12), 1649–1668 (2012)](https://doi.org/10.1109/TCSVT.2012.2221191), [Wikipedia, High Efficiency Video Coding](https://en.wikipedia.org/wiki/High_Efficiency_Video_Coding) | 초록 확인 |
| 2018–2019 | AOMedia가 로열티 프리 코덱 AV1(2018)과 이를 정지 이미지 포맷으로 감싼 AVIF(2019)를 공개했다. AV1은 최대 $128 \times 128$ 슈퍼블록을 쿼드트리 분할뿐 아니라 수평·수직 2분할·4분할 등 10가지 패턴으로 재귀 분할해 압축 효율을 높였다. | [AOMedia, AV1 Bitstream & Decoding Process Specification](https://aomediacodec.github.io/av1-spec/), [Wikipedia, AVIF](https://en.wikipedia.org/wiki/AVIF) | 원문 확인 |
| 2020–2021 | ITU-T H.266 / ISO/IEC 23090-3(VVC)가 표준화되었다. HEVC의 순수 쿼드트리를 확장해 최대 $128 \times 128$ 블록에 **QTMT(Quadtree with Nested Multi-Type Tree)**—쿼드트리 아래에 이진·삼진 수평/수직 분할을 중첩하는 구조—를 도입해 HEVC 대비 약 50% 비트율 절감을 달성했다. | [Bross et al., *IEEE TCSVT* 31(10), 3736–3764 (2021)](https://doi.org/10.1109/TCSVT.2021.3101953), [Wikipedia, Versatile Video Coding](https://en.wikipedia.org/wiki/Versatile_Video_Coding) | 초록 확인 |
| 2023 | 3차원 공간으로 쿼드트리를 일반화한 **옥트리(octree)** 기반의 포인트 클라우드 압축 표준 MPEG G-PCC(ISO/IEC 23090-9)가 공식 국제 표준으로 발간되어 자율주행 LiDAR·3D 공간 데이터 압축에 활용되고 있다. | [Wikipedia, Octree](https://en.wikipedia.org/wiki/Octree) | 2차 출처 |

## 2026년 12월 현재

원서가 소개한 순수 이진 픽셀 쿼드트리는 자연 사진이나 컬러 정지 이미지 저장 포맷으로는 주류가 되지 못했다. 실제 사진은 균일한 흑백 사분면이 드물어(320쪽 문제 2의 최악 사례에 가까움) 변환 코딩(DCT·웨이브릿)과 엔트로피 코딩이 훨씬 높은 압축률을 주기 때문이다.

그럼에도 "영상의 복잡한 영역은 잘게, 평탄한 영역은 굵게 재귀 분할한다"는 쿼드트리의 핵심 발상은 현대 영상 압축의 중심 구조로 살아남아 확장되었다. H.265/HEVC의 순수 쿼드트리 CTU는 AV1의 확장 재귀 분할과 H.266/VVC의 QTMT 구조로 진화했으며, HEIF·AVIF를 통해 정지 이미지 저장에도 그대로 쓰인다. 또한 쿼드트리와 그 3차원 확장인 옥트리는 GIS 공간 색인, 실시간 3D 렌더링, 포인트 클라우드 압축(MPEG G-PCC)에서 여전히 핵심 자료구조다.
