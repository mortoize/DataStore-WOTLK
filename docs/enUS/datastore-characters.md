# DataStore_Characters

Character identity, level, money and location.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Characters/. Existing module methods and character keys are preserved.

Public method names found in the module: `GetCharacterClass`, `GetCharacterFaction`, `GetCharacterGender`, `GetCharacterLevel`, `GetCharacterName`, `GetCharacterRace`, `GetClassColor`, `GetColoredCharacterFaction`, `GetColoredCharacterName`, `GetGuildInfo`, `GetLastLogout`, `GetLocation`, `GetMoney`, `GetPlayTime`, `GetRestXP`, `GetRestXPRate`, `GetXP`, `GetXPMax`, `GetXPRate`, `IsResting`, `OnDisable`, `OnEnable`, `OnInitialize`, `PLAYER_LEVEL_UP`, `RestXP`, `TIME_PLAYED_MSG`, `XP`, `XPMax`.
