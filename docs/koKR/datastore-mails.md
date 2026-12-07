# DataStore_메일

메일박스 내용 및 만료 정보

이 공급자를 활성화하고 각 문자에 로그인하여 관찰을 새로 고침합니다. 필요한 경우 관련 게임 창을 엽니 다 (은행, 우편함, 경매 집 또는 직업). 다른 문자 및 닫힌 창은 캐시 된 데이터를 제공 할 수 있습니다. 소비자 코드는 공급자 가용성 및 timestamps를 검사해야 합니다.

구현 및 API 참조 : Source/DataStore_Mails/. Existing 모듈 방법 및 문자 키가 보존됩니다.

모듈에서 발견 된 공개 방법 이름 : `GetMailAttachments`, `GetMailExpiry`, `GetMailInfo`, `GetMailItemCount`, `GetMailSender`, `GetMailSubject`, `GetMailboxLastVisit`, `GetNumExpiredMails`, `GetNumMails`, `IsMailBoxOpen`, `OnDisable`, `OnEnable`, `OnInitialize`, `SaveMailAttachmentToCache`, `SaveMailToCache`, `SetupOptions`.
