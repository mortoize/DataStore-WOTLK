if not DataStore then return end

local addonName = "DataStore_Auctions"
local addon = _G[addonName]
local L = LibStub("AceLocale-3.0"):GetLocale(addonName)
local nativeLocale=L
L=setmetatable({},{__index=function(_,key)local UI=_G["DataStore-WOTLK_DocumentationLocale"];return UI and UI:Source(key)or nativeLocale[key]end})

function addon:SetupOptions()
	DataStore:AddOptionCategory(DataStoreAuctionsOptions, addonName, "DataStore")

	-- localize options
	DataStoreAuctionsOptions_AutoClearExpiredItemsText:SetText(L["Automatically clear expired auctions and bids"])
	DataStore:SetCheckBoxTooltip(DataStoreAuctionsOptions_AutoClearExpiredItems, L["CLEAR_ITEMS_TITLE"], L["CLEAR_ITEMS_ENABLED"], L["CLEAR_ITEMS_DISABLED"])
	
	-- restore saved options to gui
	DataStoreAuctionsOptions_AutoClearExpiredItems:SetChecked(DataStore:GetOption(addonName, "AutoClearExpiredItems"))
end
