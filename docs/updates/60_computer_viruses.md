# 60장. 컴퓨터 바이러스 (Computer Viruses)

- 원서: 60장, 396–402쪽 (1993년판)
- 상태: `전제 바뀜`
- 한 줄 요약: ROM 불감염·파괴자 동기·메인프레임 전용 웜이라는 원서의 전제는 UEFI 펌웨어 부트킷과 랜섬웨어·국가 배후 사이버전 생태계로 깨졌으며, 끝없는 공방전 예측은 그대로 현실화되었다.

## 원서의 말

원서는 1980년대 초부터 마이크로컴퓨터를 공격한 DOS 기반 파일 감염형·부트 섹터·메모리 상주 바이러스를 설명한다(396–400쪽). 부팅 단계별 감염 지점을 나열하면서 **"하드웨어의 읽기 전용 메모리(ROM)에 저장된 초기 루틴은 한 번 설치되면 감염될 수 없다. 애초에 그런 메모리에는 쓸 수 없기 때문이다(The primary routines, stored in the read-only memory (ROM) portion of the computer hardware, cannot be infected once they are installed. After all, such memory cannot be written on.)"**라고 단언한다(399쪽).

바이러스의 목적에 대해서는 13일의 금요일 트리거 폭탄(파일 삭제)이나 성가신 메시지 출력 등 "소프트웨어 파괴자(software vandal)의 감정적 만족(emotional payoff)"으로 설명한다(400–401쪽). 또한 바이러스(DOS 등 숙주 환경 의존)와 웜(독립 실행, "일반적으로 마이크로컴퓨터가 아니라 메인프레임을 감염"시키며 1988년 인터넷 모리스 웜이 대표적)을 구분한다(401쪽). 끝으로 Fred Cohen과 Eugene Spafford의 연구를 인용해 **"모든 시스템에는 침투 경로가 있고, 모든 바이러스에는 방어책이 있다(For every system there is a way in, for every virus there is a defence)"**는 끝없는 공방전 전망을 제시한다(401쪽).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | 대만에서 제작된 **CIH(체르노빌)** 바이러스가 재기록 가능한 플래시 BIOS를 덮어써 메인보드를 부팅 불능 상태로 만들었다. 하드웨어 초기 부팅 코드는 쓸 수 없어 감염 불가능하다던 원서 399쪽의 전제가 플래시 ROM 보급과 함께 깨지기 시작했다. | [Wikipedia, CIH (computer virus)](https://en.wikipedia.org/wiki/CIH_(computer_virus)) | 2차 출처 |
| 2000–2003 | **ILOVEYOU**(2000) 이메일 웜과 **SQL Slammer**(2003) 네트워크 웜 등이 전 세계 PC와 윈도우 서버를 수 시간~수십 분 만에 마비시켰다. 개인용 컴퓨터가 인터넷에 상시 연결되면서 "웜은 주로 메인프레임을 감염시킨다"는 원서 401쪽의 구분이 사실상 소멸했다. | [Wikipedia, ILOVEYOU](https://en.wikipedia.org/wiki/ILOVEYOU), [Wikipedia, SQL Slammer](https://en.wikipedia.org/wiki/SQL_Slammer) | 2차 출처 |
| 2010 | 에어갭 산업제어시스템(PLC)과 이란 나탄즈 핵시설의 원심분리기를 표적으로 삼은 **Stuxnet**이 공개되었다. 다수의 제로데이 취약점과 탈취된 디지털 인증서를 결합해 물리적 설비를 파괴한 최초의 국가 배후 사이버 무기로, "감정적 만족을 노린 파괴자"(400쪽)의 시대가 끝났음을 보여 주었다. | [Wikipedia, Stuxnet](https://en.wikipedia.org/wiki/Stuxnet) | 2차 출처 |
| 2017 | **WannaCry**가 SMBv1 취약점(MS17-010, EternalBlue)을 이용한 자동 전파 웜 기능과 파일 암호화 금전 갈취(랜섬웨어)를 결합해 전 세계 병원·기업·기관을 동시 마비시켰다. 같은 해 파괴형 와이퍼 NotPetya도 대규모 피해를 일으켰다. | [CISA, Indicators Associated With WannaCry Ransomware (2017-05-12)](https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware) | 원문 확인 |
| 2018 | ESET가 실제 공격(Sednit/APT28)에서 사용된 최초의 야생 **UEFI 펌웨어 루트킷 LoJax**를 공개했다. 메인보드 SPI 플래시 메모리에 악성 UEFI 모듈을 심어 하드디스크 교체나 OS 재설치 후에도 생존함으로써, 원서 399쪽의 ROM 불감염 가정이 완전히 무너졌다. | [ESET WeLiveSecurity, LoJax: First UEFI rootkit found in the wild (2018-09-27)](https://www.welivesecurity.com/2018/09/27/lojax-first-uefi-rootkit-found-wild-courtesy-sednit-group/) | 원문 확인 |
| 2020 | **SolarWinds** 빌드 파이프라인을 변조해 정상 서명된 소프트웨어 업데이트에 백도어를 심은 공급망 공격이 드러났다. 개별 실행 파일 감염(398–399쪽)에서 신뢰 체인 자체를 침해하는 형태로 공격 면이 이동했다. | [Wikipedia, 2020 United States federal government data breach](https://en.wikipedia.org/wiki/2020_United_States_federal_government_data_breach) | 2차 출처 |
| 2023 | ESET가 최신 패치가 적용된 Windows 11에서 **UEFI Secure Boot**까지 우회(CVE-2022-21894 악용)해 BitLocker·HVCI·Defender를 무력화하는 야생 UEFI 부트킷 **BlackLotus**를 확인했다. | [ESET WeLiveSecurity, BlackLotus UEFI bootkit: Myth confirmed (2023-03-01)](https://www.welivesecurity.com/2023/03/01/blacklotus-uefi-bootkit-myth-confirmed/) | 원문 확인 |
| 2021–2026 | 암호화·데이터 탈취·협박을 분업화한 **서비스형 랜섬웨어(RaaS)**가 산업화되어 의료·에너지·인프라에 반복적 타격을 입히고 있다(미국 CISA의 `#StopRansomware` 상시 대응 체계 등). 정적 시그니처 탐지(402쪽 문제 2–3)는 파일리스(fileless) 공격과 다형성 멀웨어 앞에서 한계를 보이며 EDR·행위 탐지·AI 기반 방어와 공격의 공방으로 이어지고 있다. | [CISA, Stop Ransomware](https://www.cisa.gov/stopransomware), [Wikipedia, Ransomware](https://en.wikipedia.org/wiki/Ransomware) | 원문 확인 |

## 2026년 12월 현재

원서가 1993년 기준으로 세웠던 세 가지 전제—① ROM 초기 부팅 루틴은 쓸 수 없어 감염 불가능하다(399쪽), ② 바이러스는 파괴자의 감정적 만족을 위한 것이다(400쪽), ③ 웜은 메인프레임 중심이다(401쪽)—는 모두 뒤집혔다. 플래시 가능한 BIOS/UEFI 보급 이후 LoJax(2018)와 BlackLotus(2023) 같은 펌웨어 루트킷·부트킷이 실전에 등장했고, 멀웨어 생태계는 개인 파괴자에서 조직화된 금전적 랜섬웨어(RaaS)와 국가 배후 공급망·인프라 공격으로 재편되었다.

반면 원서가 Cohen과 Spafford를 통해 제시한 **"모든 시스템에는 침투 경로가 있고, 모든 바이러스에는 방어책이 있다"**는 장기 전망(401쪽)과(이론적으로는 Fred Cohen이 1980년대에 보인 일반 바이러스 탐지의 결정 불가능성과 맞물려) 끝없는 공방 구도는 2026년 12월 현재도 정확히 유지되고 있다. 하드웨어 신뢰 루트(TPM·Secure Boot), 메모리 안전 언어, 코드 서명, 행위 기반 EDR과 AI 방어가 고도화되었지만, 취약점 악용·공급망 침해·AI 지원 공격 역시 함께 진화하며 공방은 계속되고 있다.
