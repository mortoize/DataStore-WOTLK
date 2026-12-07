# DataStore_Auctions

Observed auctions and bids.

Enable this provider and log in on each character to refresh its observations. Open the relevant game window when required (bank, mailbox, auction house or profession). Other characters and closed windows can only provide cached data. Consumer code must check provider availability and timestamps.

Implementation and API reference: Source/DataStore_Auctions/. Existing module methods and character keys are preserved.

Public method names found in the module: `AUCTION_HOUSE_CLOSED`, `AUCTION_HOUSE_SHOW`, `ClearAuctionEntries`, `GetAuctionHouseItemCount`, `GetAuctionHouseItemInfo`, `GetAuctionHouseLastVisit`, `GetNumAuctions`, `GetNumBids`, `OnDisable`, `OnEnable`, `OnInitialize`, `SetupOptions`.
