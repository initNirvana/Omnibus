# 52장. 텍스트 압축 (Text Compression)

- 원서: 52장, 345–350쪽 (1993년판)
- 상태: `진전, 기록 경신`
- 한 줄 요약: 허프만 부호는 지금도 압축 형식 안에서 쓰이지만, 압축률 기록은 다음 글자를 예측하는 신경망이 세우고 있다.

## 원서의 말

원서는 텍스트 압축 방법으로 허프만 부호화(Huffman coding)를 소개한다(345–349쪽). 기호 $s_i$가 나올 확률 $p_i$를 보고 이진 트리를 아래에서 위로 쌓아, 기호마다 정수 길이의 이진 부호를 준다. 이렇게 하면 평균 부호 길이 $L$이 가장 짧다고 설명하는데, 정수 길이 부호 가운데 그렇다는 말이다. 일곱 글자 예의 평균은 2.67비트다(346–347쪽).

저장할 때마다 트리를 만들지 않으려면, 영어 문장의 평균 확률(A–Z와 공백, 27개 기호)로 트리 하나를 만들어 두고 계속 쓰면 된다고 덧붙인다(349쪽). 압축 전후의 비트 수를 견주는 압축비(compression ratio)도 연습문제에 나온다(350쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1994 | 버로스(Burrows)와 휠러(Wheeler)가 글자 순서를 바꿔 비슷한 문맥의 글자를 한데 모으는 변환(BWT)을 발표했다. 바꾼 순서는 되돌릴 수 있다. 글자 하나하나의 빈도만 보는 허프만 부호화보다 더 줄일 수 있다. `bzip2`가 이 방법을 쓴다. | [Burrows & Wheeler, *A Block-sorting Lossless Data Compression Algorithm* (SRC Research Report 124)](https://www.cl.cam.ac.uk/teaching/0304/DSAlgs/SRC-124.pdf) | 원문 확인 |
| 2013–2014 | 야레크 두다(Jarek Duda)가 비대칭 수 체계(ANS)를 정리했다. 허프만 부호는 기호마다 비트를 정수 개로만 줄 수 있어 낭비가 생긴다. ANS는 산술 부호화만큼 줄이면서도 허프만처럼 빨리 푼다. 원서의 일곱 글자 예에서 이론 한계는 약 2.64비트다(확률로 직접 계산). | [Duda, *Asymmetric numeral systems* (arXiv:1311.2540)](https://arxiv.org/abs/1311.2540) | 초록 확인 |
| 2015 | HTTP/2의 헤더 압축 HPACK이 인터넷 표준 문서로 나왔다. 많은 헤더 표본의 통계로 만든 허프만 부호표 하나를 모두가 같이 쓴다. 트리를 한 번만 만들어 두자는 원서 349쪽의 생각과 같다. | [IETF, *RFC 7541: HPACK* (2015-05)](https://www.rfc-editor.org/rfc/rfc7541) | 원문 확인 |
| 2016 | 구글이 만든 압축 형식 브로틀리(Brotli)의 규격이 공개되었다. 같은 내용이 또 나오면 앞의 것을 가리키는 LZ77과 허프만 부호화에, 자주 쓰는 말을 미리 담은 고정 사전을 더했다. | [IETF, *RFC 7932: Brotli Compressed Data Format* (2016-07)](https://datatracker.ietf.org/doc/html/rfc7932) | 원문 확인 |
| 2018–2021 | ANS 계열의 부호화(FSE)와 허프만 부호화를 함께 쓰는 Zstandard의 규격이 `RFC 8478`(2018년 10월)로 나왔다가 `RFC 8878`(2021년 2월)로 바뀌었다. 페이스북이 2016년에 공개한 형식이다. | [IETF, *RFC 8878: Zstandard Compression* (2021-02)](https://datatracker.ietf.org/doc/html/rfc8878), [Facebook (2016-08-31)](https://engineering.fb.com/2016/08/31/core-data/smaller-and-faster-data-compression-with-zstandard/) | 원문 확인 |
| 2023–2024 | 딜레탕(Delétang) 등이 큰 언어모델을 압축기로 쓰는 실험을 했다. 모델이 다음에 올 내용을 잘 맞힐수록 짧게 줄어든다. 주로 글로 학습한 Chinchilla 70B가 이미지(원래 크기의 43.4%, PNG는 58.5%)와 음성(16.4%, FLAC은 30.3%)에서도 전용 압축기를 앞섰다. | [Delétang et al., *Language Modeling Is Compression* (arXiv:2309.10668)](https://arxiv.org/abs/2309.10668) | 초록 확인 |
| 2026 | 영어 위키백과 글 1 GB(`enwik9`)를 줄이는 허터 상(Hutter Prize) 기록이 6월과 7월에 세 번 바뀌었다. 7월 24일 블라디미르 이바노프(Vladimir Ivanov)의 `fx2-cmix-T`가 압축 해제기를 포함해 100,424,672바이트(약 10분의 1)를 기록했다. | [Hutter Prize](http://prize.hutter1.net/) | 원문 확인 |
| 2026 | 시간과 메모리 제한이 없는 다른 순위표에서는 기록이 12월에 87,959,096바이트까지 내려갔다. 상위권 프로그램은 모두 트랜스포머(언어모델에 쓰는 신경망)를 쓴다. 같은 표에서 `gzip`은 322,630,796바이트다. 운영자는 남이 낸 결과를 직접 확인하지 않았다고 밝힌다. | [Large Text Compression Benchmark (2026-12-22)](https://www.mattmahoney.net/dc/text.html) | 원문 확인 |

## 2026년 12월 현재

허프만 부호화는 정수 길이 부호로는 여전히 최적이고 Brotli와 Zstandard 안에서도 쓰인다. 비트를 정수 개로만 준다는 약점은 ANS가 메웠다.

더 크게 달라진 것은 확률을 얻는 방법이다. 원서 349쪽은 글자마다 고정된 확률을 썼다. 요즘 기록을 세우는 프로그램은 앞의 글을 읽고 다음 글자의 확률을 그때그때 예측한다. 그만큼 느려서 허터 상 기록 프로그램은 1 GB를 처리하는 데 약 50시간이 걸린다.
