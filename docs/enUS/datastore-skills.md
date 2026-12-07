# DataStore_Skills

Original-client data provider.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Skills/. Existing module methods and character keys are preserved.

Public method names found in the module: `CHAT_MSG_SKILL`, `GetCookingRank`, `GetFirstAidRank`, `GetFishingRank`, `GetPrimaryProfessions`, `GetRidingRank`, `GetSecondaryProfessions`, `GetSkillInfo`, `GetSkillInfoByCategory`, `OnDisable`, `OnEnable`, `OnInitialize`, `PLAYER_ALIVE`.
