# DataStore_컨테이너

부대 및 은행 내용 관찰. 은행 데이터는 은행 방문이 필요합니다.

이 공급자를 활성화하고 각 문자에 로그인하여 관찰을 새로 고침합니다. 필요한 경우 관련 게임 창을 엽니 다 (은행, 우편함, 경매 집 또는 직업). 다른 문자 및 닫힌 창은 캐시 된 데이터를 제공 할 수 있습니다. 소비자 코드는 공급자 가용성 및 timestamps를 검사해야 합니다.

구현 및 API 참조 : Source/DataStore_Containers/. Existing 모듈 방법 및 문자 키가 보존됩니다.

모듈에서 발견 된 공개 방법 이름 : `ClientDate`, `ClientHour`, `ClientMinute`, `DBUpdaters`, `DeleteGuild`, `GetContainer`, `GetContainerCooldownInfo`, `GetContainerInfo`, `GetContainerItemCount`, `GetContainerSize`, `GetContainers`, `GetCooldown`, `GetCount`, `GetDBVersion`, `GetFreeSlots`, `GetGuildBankFaction`, `GetGuildBankItemCount`, `GetGuildBankMoney`, `GetGuildBankTab`, `GetGuildBankTabIcon`, `GetGuildBankTabItemCount`, `GetGuildBankTabLastUpdate`, `GetGuildBankTabName`, `GetGuildBankTabSuppliers`, `GetGuildMemberBankTabInfo`, `GetLink`, `GetNumBagSlots`, `GetNumBankSlots`, `GetNumFreeBagSlots`, `GetNumFreeBankSlots`, `GetSize`, `GetSlotInfo`, `ImportGuildBankTab`, `OnDisable`, `OnEnable`, `OnInitialize`, `RejectBankTabRequest`, `RequestGuildMemberBankTab`, `SendBankTabToGuildMember`, `ServerHour`, `ServerMinute`, `SetDBVersion`.
