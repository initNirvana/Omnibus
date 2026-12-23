# 52장. 텍스트 압축 (Text Compression)

- 원서: 52장, 345–350쪽 (1993년판)
- 상태: `진전, 기록 경신`
- 한 줄 요약: 원서가 다룬 정적 기호 확률 기반 허프만 부호화는 1994년 BWT, 2013년 비대칭 수 체계(ANS)·Zstandard를 거쳐 2023–2026년에는 대형 언어모델과 신경망 문맥 혼합기(허터 상 100.4 MB 기록)로 확장되었다.

## 원서의 말

원서는 텍스트 압축의 핵심 기법으로 **허프만 부호화(Huffman coding)**를 소개한다(345–349쪽). 각 기호 $s_i$의 출현 확률 $p_i$로 이진 트리를 상향식으로 구축해 기호마다 정수 길이의 이진 부호어를 부여하며, 이 방식이 평균 부호 길이 $L$을 최소화(정수 길이 접두 부호 중 최소)한다고 설명한다(346–347쪽).

또한 텍스트를 저장할 때마다 트리를 새로 만들지 않기 위해 영어 문장의 평균 기호 확률 분포(A–Z 및 공백 27개 기호)에 맞춘 고정된 일반 트리를 쓸 수 있다고 설명하며, 압축 전후 비트 수의 비율인 압축률(compression ratio) 개념을 제시한다(349–350쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | 버로스(Burrows)와 휠러(Wheeler)가 블록 정렬 변환(**BWT**, Burrows-Wheeler Transform)을 발표해, 단일 기호 빈도만 보는 허프만 부호화를 넘어 문맥상 유사한 문자를 인접시켜 텍스트 압축률을 크게 높이는 토대를 마련했다(`bzip2` 등의 기반). | [Burrows & Wheeler, *A Block-sorting Lossless Data Compression Algorithm* (DEC SRC Research Report 124, 1994; Wikipedia 정리)](https://en.wikipedia.org/wiki/Burrows%E2%80%93Wheeler_transform) | 2차 출처 |
| 2013–2014 | 야레크 두다(Jarek Duda)가 **비대칭 수 체계(ANS, Asymmetric Numeral Systems)**를 체계화했다. 기호당 정수 비트만 배정해 섀넌 엔트로피 대비 손실이 생기던 허프만 부호화의 근본 한계를 극복하면서도, 산술 부호화의 압축률과 허프만 수준의 고속 복호 속도를 단일 자연수 상태와 작은 테이블(tANS)로 양립시켰다. | [Duda, *Asymmetric numeral systems* (arXiv:1311.2540)](https://arxiv.org/abs/1311.2540) | 초록 확인 |
| 2016 | 구글이 사전 기반 LZ77, 정적 영어·웹 사전, 허프만 부호화를 결합한 **브로틀리(Brotli)** 포맷을 IETF 표준(`RFC 7932`, 2016년 7월)으로 발표해 웹 텍스트 전송의 표준 압축기로 자리잡았다. | [IETF, *RFC 7932: Brotli Compressed Data Format* (2016-07)](https://datatracker.ietf.org/doc/html/rfc7932) | 원문 확인 |
| 2018–2021 | 테이블 기반 ANS(Finite State Entropy, FSE)와 허프만 부호화를 결합한 **Zstandard(Zstd)**가 IETF 표준(`RFC 8478` 2018년 10월, 개정 `RFC 8878` 2021년 2월)으로 제정되어 운영체제·데이터베이스·통신 전반에서 고전적 DEFLATE/허프만 계열을 빠르게 대체했다. | [IETF, *RFC 8878: Zstandard Compression* (2021-02)](https://datatracker.ietf.org/doc/html/rfc8878) | 원문 확인 |
| 2023–2024 | 구글 딥마인드 연구진(Delétang et al.)이 *"Language Modeling Is Compression"* (arXiv 2023; ICLR 2024)에서 산술 부호화와 결합한 대형 언어모델(LLM)이 정적 문자 빈도표를 압도하는 범용 무손실 압축기임을 입증했다. 텍스트 위주로 학습된 Chinchilla 70B는 이미지(ImageNet 43.4% vs PNG 58.5%)와 음성(LibriSpeech 16.4% vs FLAC 30.3%)에서도 전용 압축기를 앞섰다. | [Delétang et al., *Language Modeling Is Compression* (arXiv:2309.10668)](https://arxiv.org/abs/2309.10668) | 초록 확인 |
| 2026 | 1 GB 영어 위키백과 텍스트(`enwik9`)의 무손실 압축 한계를 겨루는 **허터 상(Hutter Prize)**(2006년 출범)에서 2026년 6–7월 세 차례 연속 기록이 경신되며, 2026년 7월 24일 블라디미르 이바노프(`fx2-cmix-T`)가 압축 해제기 포함 총 **100,424,672바이트**(압축비 9.96배, 약 0.80비트/바이트)에 도달했다. | [Hutter Prize Official Site (`prize.hutter1.net`)](http://prize.hutter1.net/) | 원문 확인 |

## 2026년 12월 현재

원서가 소개한 허프만 부호화는 정수 길이 접두 부호로서의 최적성과 단순한 구현 덕분에 Brotli·Zstandard 같은 현대 범용 압축기 내부의 리터럴 부호화 단계에도 여전히 살아 있다. 그러나 엔트로피 부호화 단계 자체는 2013년 이후 ANS(FSE)가 허프만의 속도-압축률 절충을 깨며 사실상의 새 표준으로 자리잡았다.

더 큰 변화는 원서 349쪽의 고정 영어 문자 빈도표처럼 기호 독립성을 가정하던 확률 모델링에서 일어났다. 현대 텍스트 압축은 문맥 혼합(context mixing)과 신경망·대형 언어모델을 결합해 다음 문자의 조건부 확률을 예측하는 문제로 재정립되었으며, 2026년 허터 상 기록은 1 GB 영어 백과사전을 10분의 1 수준(약 100.4 MB)까지 무손실로 줄이는 단계에 이르렀다.
