# DataStore_Inventory

Equipped items and equipment snapshots.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Inventory/. Existing module methods and character keys are preserved.

Public method names found in the module: `GET_ITEM_INFO_RECEIVED`, `GetAverageItemLevel`, `GetGuildMemberAverageItemLevel`, `GetGuildMemberInventoryItem`, `GetInventory`, `GetInventoryItem`, `GetInventoryItemCount`, `GetSource`, `OnDisable`, `OnEnable`, `OnInitialize`, `RequestGuildMemberEquipment`, `SetupOptions`.
