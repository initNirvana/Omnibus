# 60장. 컴퓨터 바이러스 (Computer Viruses)

- 원서: 60장, 396–402쪽 (1993년판)
- 상태: 전제 바뀜
- 한 줄 요약: 감염될 수 없다던 시작 프로그램이 공격받았다. 웜은 대형 컴퓨터를 넘어 개인용 컴퓨터와 작은 기기로 퍼졌다.

## 원서의 말

원서는 1980년대 초부터 마이크로컴퓨터를 공격한 바이러스를 설명한다. 바이러스는 프로그램 파일이나 디스크의 부트 섹터에 숨거나 메모리에 눌러앉는다(396–400쪽). 부팅 과정에서 감염될 수 있는 곳을 짚으면서, 읽기 전용 메모리(ROM)에 든 첫 루틴은 한번 설치되면 감염될 수 없다고 말한다. 내용을 고쳐 쓸 수 없는 메모리이기 때문이다(399쪽).

바이러스를 만드는 이유로는 소프트웨어를 망가뜨리는 사람이 얻는 "감정적 보상(emotional payoff)"을 든다(400쪽). 바이러스와 웜도 구분한다. 바이러스는 DOS 같은 환경에 기대어 퍼지고, 웜은 독립된 프로그램으로 보통 마이크로컴퓨터가 아니라 메인프레임(대형 컴퓨터)을 감염시킨다. 1988년의 인터넷 웜은 단어 목록으로 비밀번호를 맞혔다(401쪽). Cohen과 Spafford 같은 연구자의 장기 전망은 이렇게 요약한다. 어떤 시스템이든 들어가는 길이 있고, 어떤 바이러스든 막는 방법이 있다(401쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | 대만에서 CIH(체르노빌) 바이러스가 발견되었다. 정해진 날이 되면 디스크를 덮어쓰고, 일부 컴퓨터에서는 메인보드의 플래시 BIOS까지 덮어써 켜지지 않게 만들었다. 시작 프로그램을 고쳐 쓸 수 있는 메모리에 담게 되면서 399쪽의 전제가 깨졌다. | [F-Secure, CIH](https://www.f-secure.com/v-descs/cih) | 원문 확인 |
| 1999 | 멜리사 바이러스가 워드 문서의 매크로에 숨어 전자우편으로 퍼졌다. 주소록마다 앞의 50개 주소로 자신을 보냈다. 원서가 꼽은 감염 대상(400쪽)은 디스크와 프로그램이고, 문서는 없었다. | [CERT 권고문 CA-99-04](https://minnie.tuhs.org/ftp/pub/cert/cert_advisories/CA-99-04-Melissa-Macro-Virus.txt) | 원문 확인 |
| 2000–2003 | 전자우편 웜 ILOVEYOU(2000)는 주소록의 모든 주소로 자신을 보냈다. SQL 슬래머(2003)는 취약한 컴퓨터를 10분 만에 90% 넘게 감염시켰다. 표적은 Microsoft의 데이터베이스가 도는 서버와 개인용 컴퓨터였다. 웜은 주로 메인프레임을 감염시킨다는 401쪽의 구분과 맞지 않는다. | [CERT 권고문 CA-2000-04](https://attrition.org/security/advisory/cert/cert-advisory/CA-00.04.windows), [Moore et al., CAIDA (2003)](https://www.caida.org/catalog/papers/2003_sapphire/) | 원문 확인 (ILOVEYOU), 초록 확인 (슬래머) |
| 2010 | 스턱스넷이 발견되었다. 이동식 디스크와 내부망으로 퍼져 산업 설비의 제어 장치를 몰래 다시 프로그래밍했고, 감염은 이란에 몰려 있었다. 원서의 "감정적 보상"(400쪽)으로는 설명하기 어려운 공격이다. | [Symantec, W32.Stuxnet Dossier](https://css.csail.mit.edu/6.566/2018/readings/stuxnet.pdf) | 원문 확인 |
| 2016 | 미라이가 카메라와 공유기 같은 기기를 최대 약 60만 대 감염시켰다. 미리 정한 아이디와 비밀번호 62쌍을 시도했다. 1988년 웜(401쪽)의 비밀번호 추측이 작은 기기에서 다시 통했다. | [Antonakakis et al., USENIX Security 2017](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis) | 원문 확인 |
| 2017 | 워너크라이가 윈도우의 파일 공유(SMB) 취약점을 타고 퍼지며 파일을 암호화하고 돈을 요구했다. 같은 해 데이터를 망가뜨리는 NotPetya도 큰 피해를 냈다. | [CISA 경보 (2017-05-12)](https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware) | 원문 확인 (워너크라이) |
| 2018 | ESET이 실제 공격에서 발견된 첫 UEFI 루트킷(시작 펌웨어에 숨는 악성 코드) LoJax를 공개했다. 메인보드의 플래시 메모리에 들어 있어 운영체제를 다시 깔거나 하드디스크를 바꿔도 남는다. 399쪽에서 안전하다던 자리에 악성 코드가 숨게 되었다. | [ESET, LoJax (2018-09-27)](https://www.welivesecurity.com/2018/09/27/lojax-first-uefi-rootkit-found-wild-courtesy-sednit-group/) | 원문 확인 |
| 2020 | 솔라윈즈의 관리 소프트웨어 Orion에 백도어가 심긴 사실이 드러났다. 이용자는 정상 제품을 받으면서 백도어도 함께 받았다. 파일을 하나씩 감염시키는 방식(398–399쪽)과 달리 배포 과정을 노렸다. | [CISA AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a) | 원문 확인 |
| 2021–2026 | 악성 코드를 빌려주고 역할을 나눠 돈을 버는 서비스형 랜섬웨어가 퍼졌다. 미국과 영국, 호주의 기관이 2022년에 함께 경고했고, CISA는 대응 안내를 계속 제공한다. | [CISA AA22-040A (2022)](https://www.cisa.gov/uscert/ncas/alerts/aa22-040a), [CISA, Stop Ransomware](https://www.cisa.gov/stopransomware) | 원문 확인 |
| 2023 | ESET이 UEFI 부트킷 BlackLotus를 분석했다. 시작할 때 서명을 확인하는 Secure Boot를 우회해, 최신 업데이트를 마친 윈도우 11에서도 동작했다. 2026년 10월에는 Kaspersky가 이를 고쳐 만든 BlackX를 공개했다. 예전에 알려진 약점을 썼는데, 보안 패치를 설치한 뒤 따로 해야 하는 설정을 마치지 않은 곳이 많아 여전히 통했다. | [ESET, BlackLotus (2023-03-01)](https://www.welivesecurity.com/2023/03/01/blacklotus-uefi-bootkit-myth-confirmed/), [Kaspersky, BlackX (2026-10-21)](https://www.kaspersky.com/about/press-releases/beneath-the-operating-system-kaspersky-discovers-blackx-bootkit-targeting-diplomatic-organizations-in-central-asia) | 원문 확인 |
| 2025–2026 | 샤이훌루드 웜이 자바스크립트 저장소 npm의 패키지 500개 이상을 감염시켰다. 훔친 개발자 인증 정보로 다른 패키지에 자신을 넣었다. 디스크에서 다음 파일을 찾던 바이러스(398쪽)처럼 저장소에서 다음 패키지를 찾는다. 2026년 8월에도 같은 방식으로 퍼지는 웜이 npm 패키지 400개 이상을 감염시켰다고 Microsoft가 보고했다. | [CISA 경보 (2025-09-23)](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem), [Microsoft, ChainDrop (2026-08-04)](https://www.microsoft.com/en-us/security/blog/2026/08/04/chaindrop-supply-chain-compromise-anatomy-self-propagating-worm/) | 원문 확인 |

## 2026년 12월 현재

원서의 설명 가운데 세 가지는 이제 맞지 않는다. 시작 프로그램은 고쳐 쓸 수 있는 메모리에 담기면서 감염될 수 있게 되었다(399쪽). 악성 코드를 만드는 이유는 감정적 보상(400쪽)에서 돈과 산업 설비 파괴로 넓어졌다. 웜은 메인프레임(401쪽)보다 개인용 컴퓨터와 서버, 작은 기기에서 더 큰 문제가 되었다.

들어가는 길과 막는 방법이 끝없이 맞선다는 전망(401쪽)은 지금도 맞다. Secure Boot 같은 방어가 나오자 BlackLotus처럼 이를 우회하는 공격이 뒤따랐다.
