# DataStore_Reputations

Faction standing snapshots.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Reputations/. Existing module methods and character keys are preserved.

Public method names found in the module: `CHAT_MSG_COMBAT_FACTION_CHANGE`, `GetRawReputationInfo`, `GetReputationInfo`, `GetReputations`, `GetSource`, `OnDisable`, `OnEnable`, `OnInitialize`, `PLAYER_ALIVE`.
