# DataStore_Talents

Class, spec, talent and glyph snapshots.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Talents/. Existing module methods and character keys are preserved.

Public method names found in the module: `ActiveTalents`, `Class`, `GetActiveTalents`, `GetClassReference`, `GetClassTrees`, `GetGlyphInfo`, `GetGlyphLink`, `GetNumPointsSpent`, `GetNumTalents`, `GetReferenceTable`, `GetTalentInfo`, `GetTalentLink`, `GetTalentPrereqs`, `GetTalentRank`, `GetTreeInfo`, `GetTreeNameByID`, `GetTreeReference`, `ImportClassReference`, `IsClassKnown`, `Locale`, `OnDisable`, `OnEnable`, `OnInitialize`, `Order`, `PLAYER_ALIVE`, `PointsSpent`, `Version`.
