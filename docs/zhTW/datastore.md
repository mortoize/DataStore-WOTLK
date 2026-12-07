# DataStore

共享字元金鑰,模組註冊和只讀消費API.

啟用此提供者並登入每個字元以重新整理其觀察 。 需要時開啟相關的遊戲視窗(銀行,郵箱,拍賣行或專業).  其他字元和已關閉的視窗只能提供快取資料. 消費者程式碼必須檢查供應商的可用性和時間戳。

執行和API參考: Source/DataStore/. 保留了現有的模組方法和字元金鑰.

模組中發現的公用方法名稱 : `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
