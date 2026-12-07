# DataStore_Containers

Observed bag and bank contents. Bank data needs a bank visit.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Containers/. Existing module methods and character keys are preserved.

Public method names found in the module: `ClientDate`, `ClientHour`, `ClientMinute`, `DBUpdaters`, `DeleteGuild`, `GetContainer`, `GetContainerCooldownInfo`, `GetContainerInfo`, `GetContainerItemCount`, `GetContainerSize`, `GetContainers`, `GetCooldown`, `GetCount`, `GetDBVersion`, `GetFreeSlots`, `GetGuildBankFaction`, `GetGuildBankItemCount`, `GetGuildBankMoney`, `GetGuildBankTab`, `GetGuildBankTabIcon`, `GetGuildBankTabItemCount`, `GetGuildBankTabLastUpdate`, `GetGuildBankTabName`, `GetGuildBankTabSuppliers`, `GetGuildMemberBankTabInfo`, `GetLink`, `GetNumBagSlots`, `GetNumBankSlots`, `GetNumFreeBagSlots`, `GetNumFreeBankSlots`, `GetSize`, `GetSlotInfo`, `ImportGuildBankTab`, `OnDisable`, `OnEnable`, `OnInitialize`, `RejectBankTabRequest`, `RequestGuildMemberBankTab`, `SendBankTabToGuildMember`, `ServerHour`, `ServerMinute`, `SetDBVersion`.
