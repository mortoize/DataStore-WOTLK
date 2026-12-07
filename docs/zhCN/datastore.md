# DataStore

共享字符密钥,模块注册和只读消费API.

启用此提供者并登录每个字符以刷新其观察 。 需要时打开相关的游戏窗口(银行,邮箱,拍卖行或专业).  其他字符和已关闭的窗口只能提供缓存数据. 消费者代码必须检查供应商的可用性和时间戳。

执行和API参考: Source/DataStore/. 保留了现有的模块方法和字符密钥.

模块中发现的公用方法名称 : `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
