# DataStore_Characters

Идентичность персонажа, уровень, деньги и местоположение.

Позволяет этому провайдеру и войти в систему каждого персонажа, чтобы обновить свои наблюдения. При необходимости откройте соответствующее окно игры (банк, почтовый ящик, аукционный дом или профессию). Другие символы и закрытые окна могут предоставлять только кэшированные данные. Потребительский код должен проверять наличие поставщика и временные метки.

Ссылка на реализацию и API: Source/DataStore_Characters/. Сохранены существующие методы модулей и ключи символов.

Названия общедоступных методов, найденные в модуле: `GetCharacterClass`, `GetCharacterFaction`, `GetCharacterGender`, `GetCharacterLevel`, `GetCharacterName`, `GetCharacterRace`, `GetClassColor`, `GetColoredCharacterFaction`, `GetColoredCharacterName`, `GetGuildInfo`, `GetLastLogout`, `GetLocation`, `GetMoney`, `GetPlayTime`, `GetRestXP`, `GetRestXPRate`, `GetXP`, `GetXPMax`, `GetXPRate`, `IsResting`, `OnDisable`, `OnEnable`, `OnInitialize`, `PLAYER_LEVEL_UP`, `RestXP`, `TIME_PLAYED_MSG`, `XP`, `XPMax`.
