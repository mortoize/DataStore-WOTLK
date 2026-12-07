# DataStore

Общие ключи символов, регистрация модулей и пользовательский API только для чтения.

Позволяет этому провайдеру и войти в систему каждого персонажа, чтобы обновить свои наблюдения. При необходимости откройте соответствующее окно игры (банк, почтовый ящик, аукционный дом или профессию). Другие символы и закрытые окна могут предоставлять только кэшированные данные. Потребительский код должен проверять наличие поставщика и временные метки.

Ссылка на реализацию и API: Source/DataStore/. Сохранены существующие методы модулей и ключи символов.

Названия общедоступных методов, найденные в модуле: `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
