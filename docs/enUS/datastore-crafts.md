# DataStore_Crafts

Known professions, recipes and skill observations.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Crafts/. Existing module methods and character keys are preserved.

Public method names found in the module: `ClearExpiredCooldowns`, `FullLink`, `GetCraftCooldownInfo`, `GetCraftInfo`, `GetCraftLevels`, `GetCraftLineInfo`, `GetGuildCrafters`, `GetGuildMemberProfession`, `GetNumActiveCooldowns`, `GetNumCraftLines`, `GetNumRecipesByColor`, `GetProfession`, `GetProfessionInfo`, `GetProfessionSpellID`, `GetProfessions`, `GetSource`, `IsCraftKnown`, `IsTradeSkillWindowOpen`, `NumCrafts`, `OnDisable`, `OnEnable`, `OnInitialize`, `SetupOptions`, `Version`.
