# DataStore_Pets

Companion and mount observations from the original client.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Pets/. Existing module methods and character keys are preserved.

Public method names found in the module: `GetCompanionLink`, `GetCompanionList`, `GetCompanionSpellID`, `GetMountList`, `GetMountSpellID`, `GetNumPets`, `GetPetInfo`, `GetPets`, `IsPetKnown`, `OnDisable`, `OnEnable`, `OnInitialize`.
