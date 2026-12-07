# DataStore

Megosztott karakter kulcsok, modul regisztráció és csak a fogyasztó API.

Engedélyezze, hogy ez a szolgáltató, és bejelentkezés minden karakter frissíteni a megfigyelések. Nyiss ki a megfelelő játékablakot, ha szükséges (bank, postaláda, aukciós ház vagy foglalkozás). Más karakterek és zárt ablakok csak tárolt adatokat szolgáltathatnak. A fogyasztói kódnak ellenőriznie kell a szolgáltató elérhetőségét és az időbélyegzőket.

A végrehajtás és az API-hivatkozás: Source/DataStore/. A meglévő modulmódszerek és karakterkulcsok megőrződnek.

A modulban található nyilvános módszernevek: `AddOptionCategory`, `DBUpdaters`, `DeleteCharacter`, `DeleteRealm`, `GetAccounts`, `GetCharacter`, `GetCharacterTable`, `GetCharacters`, `GetDBVersion`, `GetGuild`, `GetGuildCommHandler`, `GetGuildMemberAlts`, `GetGuildMemberInfo`, `GetGuilds`, `GetModuleLastUpdate`, `GetModules`, `GetNameOfMain`, `GetNumCharactersInDB`, `GetOnlineGuildMembers`, `GetOption`, `GetRealms`, `ImportCharacter`, `ImportData`, `IsGuildMemberOnline`, `IsModuleEnabled`, `OnDisable`, `OnEnable`, `OnInitialize`, `OnUpdate`, `RegisterModule`, `SetCharacterBasedMethod`, `SetCheckBoxTooltip`, `SetDBVersion`, `SetGuildBasedMethod`, `SetGuildCommCallbacks`, `SetOption`, `SetupInfoPanel`, `SetupOptions`, `ToggleOption`, `UpdateMemoryUsage`, `UpdateMyMemoryUsage`.
