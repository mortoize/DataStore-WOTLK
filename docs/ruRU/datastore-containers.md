# DataStore_Containers

Наблюдение за сумкой и банковским содержимым. Банковские данные требуют посещения банка.

Позволяет этому провайдеру и войти в систему каждого персонажа, чтобы обновить свои наблюдения. При необходимости откройте соответствующее окно игры (банк, почтовый ящик, аукционный дом или профессию). Другие символы и закрытые окна могут предоставлять только кэшированные данные. Потребительский код должен проверять наличие поставщика и временные метки.

Ссылка на реализацию и API: Source/DataStore_Containers/. Сохранены существующие методы модулей и ключи символов.

Названия общедоступных методов, найденные в модуле: `ClientDate`, `ClientHour`, `ClientMinute`, `DBUpdaters`, `DeleteGuild`, `GetContainer`, `GetContainerCooldownInfo`, `GetContainerInfo`, `GetContainerItemCount`, `GetContainerSize`, `GetContainers`, `GetCooldown`, `GetCount`, `GetDBVersion`, `GetFreeSlots`, `GetGuildBankFaction`, `GetGuildBankItemCount`, `GetGuildBankMoney`, `GetGuildBankTab`, `GetGuildBankTabIcon`, `GetGuildBankTabItemCount`, `GetGuildBankTabLastUpdate`, `GetGuildBankTabName`, `GetGuildBankTabSuppliers`, `GetGuildMemberBankTabInfo`, `GetLink`, `GetNumBagSlots`, `GetNumBankSlots`, `GetNumFreeBagSlots`, `GetNumFreeBankSlots`, `GetSize`, `GetSlotInfo`, `ImportGuildBankTab`, `OnDisable`, `OnEnable`, `OnInitialize`, `RejectBankTabRequest`, `RequestGuildMemberBankTab`, `SendBankTabToGuildMember`, `ServerHour`, `ServerMinute`, `SetDBVersion`.
