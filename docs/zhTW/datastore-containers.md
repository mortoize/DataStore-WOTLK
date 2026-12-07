# 資料儲存器(_C)

被觀察的袋子和銀行內裝物。 銀行的資料需要銀行訪問。

啟用此提供者並登入每個字元以重新整理其觀察 。 需要時開啟相關的遊戲視窗(銀行,郵箱,拍賣行或專業).  其他字元和已關閉的視窗只能提供快取資料. 消費者程式碼必須檢查供應商的可用性和時間戳。

執行和API參考: Source/DataStore_Containers/. 保留了現有的模組方法和字元金鑰.

模組中發現的公用方法名稱 : `ClientDate`, `ClientHour`, `ClientMinute`, `DBUpdaters`, `DeleteGuild`, `GetContainer`, `GetContainerCooldownInfo`, `GetContainerInfo`, `GetContainerItemCount`, `GetContainerSize`, `GetContainers`, `GetCooldown`, `GetCount`, `GetDBVersion`, `GetFreeSlots`, `GetGuildBankFaction`, `GetGuildBankItemCount`, `GetGuildBankMoney`, `GetGuildBankTab`, `GetGuildBankTabIcon`, `GetGuildBankTabItemCount`, `GetGuildBankTabLastUpdate`, `GetGuildBankTabName`, `GetGuildBankTabSuppliers`, `GetGuildMemberBankTabInfo`, `GetLink`, `GetNumBagSlots`, `GetNumBankSlots`, `GetNumFreeBagSlots`, `GetNumFreeBankSlots`, `GetSize`, `GetSlotInfo`, `ImportGuildBankTab`, `OnDisable`, `OnEnable`, `OnInitialize`, `RejectBankTabRequest`, `RequestGuildMemberBankTab`, `SendBankTabToGuildMember`, `ServerHour`, `ServerMinute`, `SetDBVersion`.
