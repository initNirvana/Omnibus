# 53장. 디스크 운영체제 (Disk Operating Systems)

- 원서: 53장, 351–356쪽 (1993년판)
- 상태: 전제 바뀜, 진전
- 한 줄 요약: 쓸 수 없다던 시작 프로그램의 메모리는 고쳐 쓸 수 있게 되었다. 컴퓨터를 켜는 순서도 달라졌다.

## 원서의 말

원서는 컴퓨터를 켠 뒤 운영체제가 올라오는 과정을 따라간다. 처음 실행할 프로그램은 읽을 수는 있지만 쓸 수는 없는("can be read but not written") 메모리인 ROM에 들어 있다. 이 프로그램이 디스크의 정해진 자리에서 부트스트랩 로더를 읽어 실행하고, 로더가 운영체제를 불러온다(`352쪽`).

끝에서는 운영체제 하나를 완전히 만드는 일이 아마 상상할 수 있는 가장 복잡한 프로그래밍 과제일 것이라고 적는다(`355쪽`).

## 연도별 변화 (1993–2026)

| 연도 | 내용 | 출처 | 확인 |
| --- | --- | --- | --- |
| 1998 | 컴퓨터를 켤 때 처음 실행되는 BIOS를 덮어쓰려 하는 CIH 바이러스가 발견되었다. BIOS는 보통 고쳐 쓸 수 있는 플래시 메모리에 들어 있다. 미국 표준기술연구소(NIST)는 2011년에 BIOS를 함부로 고치지 못하게 막는 지침을 냈다. | [NIST SP 800-147 (2011)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-147.pdf) | 원문 확인 |
| 2009 | Klein 등이 운영체제의 핵심부인 커널 seL4가 명세대로 동작한다는 것을 컴퓨터로 검사한 증명으로 보였다. C 코드 8,700줄짜리다. 저자들은 범용 운영체제 커널 전체로는 첫 증명으로 안다고 적었다. | [Klein 등, SOSP 2009](https://www.sigops.org/s/conferences/sosp/2009/papers/klein-sosp09.pdf) | 초록 확인 |
| 2018 | ESET이 메인보드의 플래시 메모리에 숨는 악성 코드 LoJax를 공개했다. 운영체제를 다시 깔거나 하드디스크를 바꾸어도 남는다. 자세한 내용은 [60장](60_computer_viruses.md)에 있다. | [ESET, LoJax (2018-09-27)](https://www.welivesecurity.com/2018/09/27/lojax-first-uefi-rootkit-found-wild-courtesy-sednit-group/) | 원문 확인 |
| 2021 | Windows 11이 BIOS를 대신하는 UEFI를 최소 사양으로 요구했다. UEFI는 디스크의 부트 섹터 대신 EFI 시스템 파티션이라는 구역에서 운영체제를 부르는 파일을 찾는다. | [Microsoft, Windows 11 요구 사항](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements), [FreeBSD 설명서 uefi(8)](https://man.freebsd.org/cgi/man.cgi?query=uefi&sektion=8) | 원문 확인 |
| 2026 | 12월에 Microsoft가 향후 Windows 11과 Windows Server의 새 판에서 구형 BIOS(Legacy BIOS) 부팅 지원을 완전히 빼고 UEFI만 지원한다고 공식 발표했다. 2027년 1월 시험판(Windows Insider Preview)부터 적용된다. | [Microsoft KB5143468 (2026-12)](https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/12/kb5143468-legacy-bios-boot-support-removal-from-future-windows-releases), [Windows Insider 블로그 (2026-12-14)](https://blogs.windows.com/windows-insider/2026/12/14/announcing-new-builds-for-11-december-2026/) | 원문 확인 |

## 2026년 12월 현재

작은 프로그램이 더 큰 프로그램을 불러오는 큰 흐름은 원서와 같다. 그러나 첫 프로그램은 이제 고칠 수 있는 메모리에 있다. 제조사가 버그를 고칠 수 있게 되었고, 공격자가 노릴 자리도 생겼다.

운영체제가 복잡하다는 말은 지금도 맞다. seL4의 증명도 핵심부인 커널에 관한 것이고, 파일 관리나 화면까지 갖춘 운영체제 전체를 다루지는 않는다.
