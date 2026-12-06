--[[	*** DataStore_Achievements ***
Written by : Thaoky, EU-Marécages de Zangar
June 21st, 2009
--]]
if not DataStore then return end

local addonName = "DataStore_Achievements"

_G[addonName] = LibStub("AceAddon-3.0"):NewAddon(addonName, "AceConsole-3.0", "AceEvent-3.0")

local addon = _G[addonName]

local THIS_ACCOUNT = "Default"

local AddonDB_Defaults = {
	global = {
		Characters = {
			['*'] = {					-- ["Account.Realm.Name"] 
				lastUpdate = nil,
				numAchievements = 0,
				numCompletedAchievements = 0,
				numAchievementPoints = 0,
				guid = nil,
				Achievements = {},
				CompletionDates = {},
			}
		}
	}
}

-- *** Scanning functions ***


local function ScanSingleAchievement(id, isCompleted, month, day, year, target, dates, cooperate)
	if not target then addon.ThisCharacter.lastUpdate = time() end
	local Achievements = target or addon.ThisCharacter.Achievements
    dates=dates or addon.ThisCharacter.CompletionDates
	
	-- a given entry can have 3 types of values:
	--	nil	= the achievement has not been started, not even a single criteria
	--	true = the achievement has been completed, so implicitly, all criterias have been completed too
	--	string	= the achievement is partially complete, so a string of values describes the state of completion
	
	if isCompleted then
		Achievements[id] = true		-- true when completed, all criterias are completed thus
		if month and day and year then dates[id]=format("%d:%d:%d",month,day,year) end
		return
	end

	local CriteriaCache={}
	for j = 1, GetAchievementNumCriteria(id) do
		-- ** calling GetAchievementCriteriaInfo in this loop is what costs the most in terms of cpu time **
		local _, _, critCompleted, quantity, reqQuantity = GetAchievementCriteriaInfo(id, j);
        if type(reqQuantity)~="number" or type(quantity)~="number" then error("Achievement criteria unavailable") end
        if cooperate then cooperate() end
	   local currentCrit
	   
	   if critCompleted then 
	      table.insert(CriteriaCache, tostring(j))
	   else                  
	      if reqQuantity > 1 then
	         table.insert(CriteriaCache, j .. ":" .. quantity)
	      end
	   end
	end
	
	if #CriteriaCache > 0 then		-- if at least one criteria completed, save the entry, do nothing otherwise
		Achievements[id] = table.concat(CriteriaCache, ",")
	end
end

local scanFrame=CreateFrame("Frame");scanFrame:Hide()
local scanGeneration,thread,earnedDuringScan=0,nil,{}
addon.MortoizePerformance={batches=0,maxMS=0,running=false}
local function CancelAchievementScan()
    scanGeneration=scanGeneration+1;thread=nil;earnedDuringScan={}
    scanFrame:SetScript("OnUpdate",nil);scanFrame:Hide();addon.MortoizePerformance.running=false
end
local function ScanAllAchievements()
    CancelAchievementScan()
    local generation=scanGeneration
    local character=addon.ThisCharacter
    local achievements,dates,seen={},{},{}
    local function cooperate() coroutine.yield() end
    thread=coroutine.create(function()
        local function visit(id,completed,month,day,year)
            while id and not seen[id] do
                seen[id]=true
                ScanSingleAchievement(id,completed,month,day,year,achievements,dates,cooperate)
                cooperate()
                id=GetPreviousAchievement(id)
                if id and not seen[id] then id,_,_,completed,month,day,year=GetAchievementInfo(id) end
            end
        end
        for _,category in ipairs(GetCategoryList()) do
            for index=1,GetCategoryNumAchievements(category) do
                local id,_,_,completed,month,day,year=GetAchievementInfo(category,index)
                visit(id,completed,month,day,year);cooperate()
            end
        end
        if generation~=scanGeneration or addon.ThisCharacter~=character then return end
        -- Earned events during a yielded scan are authoritative over the draft.
        for id in pairs(earnedDuringScan) do
            achievements[id]=character.Achievements[id];dates[id]=character.CompletionDates[id]
        end
        character.Achievements=achievements;character.CompletionDates=dates;character.lastUpdate=time()
        if addon.SendMessage then addon:SendMessage("MORTOIZE_DATASTORE_UPDATED","Achievements") end
    end)
    addon.MortoizePerformance.running=true;scanFrame:Show()
    scanFrame:SetScript("OnUpdate",function()
        -- Initial catalogue work is optional while the player is in combat.
        if InCombatLockdown and InCombatLockdown() then return end
        local started=debugprofilestop and debugprofilestop() or 0
        local steps=0
        repeat
            local ok,why=coroutine.resume(thread);steps=steps+1
            if not ok then
                CancelAchievementScan()
                if geterrorhandler then geterrorhandler()(why) end
                return
            end
            if coroutine.status(thread)=="dead" then CancelAchievementScan();break end
        until steps>=64 or debugprofilestop and debugprofilestop()-started>=1
        local perf=addon.MortoizePerformance;perf.batches=perf.batches+1
        perf.maxMS=math.max(perf.maxMS,debugprofilestop and debugprofilestop()-started or 0)
    end)
end

local function ScanProgress()
	local char = addon.ThisCharacter
	local total, completed = GetNumCompletedAchievements()
	
	char.numAchievements = total
	char.numCompletedAchievements = completed
	char.numAchievementPoints = GetTotalAchievementPoints()
end


-- ** Mixins **
local function _GetAchievementInfo(character, achievementID)
	local achievement = character.Achievements[achievementID]
	
	if achievement then						-- if there's a value ..
		local isStarted = true				-- .. the achievement has been worked on
		local isComplete
		if achievement == true then		-- ..and might even have been completed
			isComplete = true
		end
		return isStarted, isComplete
	end
	-- implicit return of nil, nil otherwise
end
	
local function _GetCriteriaInfo(character, achievementID, criteriaIndex)
	local achievement = character.Achievements[achievementID]
	
	if type(achievement) == "string" then	-- only return criteria info if the DB value is a string

		for v in achievement:gmatch("([^,]+)") do
			local index, qty = strsplit(":", v)
			
			index = tonumber(index)
			qty = tonumber(qty)
			
			if criteriaIndex == index then
				local isStarted = true				-- .. the criteria has been worked on
				local isComplete
				if not qty then						-- ..and might even have been completed (no qty means complete)
					isComplete = true
				end
				
				-- this will return :
					-- true, true, nil		if the criteria is 100% completed
					-- true, nil, value		if the criteria is partially complete
				return isStarted, isComplete, qty
			end
		end
	end
	-- implicit return of nil, nil , nil 	(not started, not complete)
end
	
local function _GetNumAchievements(character)
	return character.numAchievements
end
	
local function _GetNumCompletedAchievements(character)
	return character.numCompletedAchievements
end
	
local function _GetNumAchievementPoints(character)
	return character.numAchievementPoints
end

local function _GetAchievementLink(character, achievementID)
	-- information sources : 
		-- http://www.wowwiki.com/AchievementLink
		-- http://www.wowwiki.com/AchievementString
	if not character.guid then return end
		
	local achievement = character.Achievements[achievementID]
	if not achievement then return end				-- exit if there's no value ..

	local link
	local completion		-- will contain: finished (0 or 1), month, day, year
	local criterias
	
	if achievement == true then	-- totally completed
		local completionDate = character.CompletionDates[achievementID]
		if not completionDate then return end		-- if there's no data yet for this achievement, the link can't be created, return nil
		
		completion = format("1:%s", completionDate)							-- ex: 1:12:19:8		1 = finished, on 12/19/2008
		criterias = "4294967295:4294967295:4294967295:4294967295"		-- 4294967295 = the highest 32-bit value = 32 bits set to 1
	else									-- partially completed
		completion = "0:0:0:-1"
		
		local bitset = { 0, 0, 0, 0 }		-- a simple array that will contain the 4 values to store into "criterias"
		local isComplete
		local numCriteria = GetAchievementNumCriteria(achievementID)
		
		for criteriaIndex = 1, numCriteria do			-- browse all criterias
			local index = ceil(criteriaIndex / 32)		-- store in bitset[1], [2] ..
			
			_, isComplete = _GetCriteriaInfo(character, achievementID, criteriaIndex)
			if isComplete then
				local pos = mod(criteriaIndex, 32)		-- pos must be within [1 .. 32]
				pos = (pos == 0) and 32 or pos			-- if the modulo leads to 0, change it to 32
				bitset[index] = bitset[index] + (2^(pos-1))		-- I'll change this to use bit functions later on, for the time being, this works fine.
			end
		end
		
		criterias = table.concat(bitset, ":")
	end
	
	local _, name = GetAchievementInfo(achievementID)
	
	return format("|cffffff00|Hachievement:%s:%s:%s:%s|h\[%s\]|h|r", achievementID, character.guid, completion, criterias, name)
end

local PublicMethods = {
	GetAchievementInfo = _GetAchievementInfo,
	GetCriteriaInfo = _GetCriteriaInfo,
	GetNumAchievements = _GetNumAchievements,
	GetNumCompletedAchievements = _GetNumCompletedAchievements,
	GetNumAchievementPoints = _GetNumAchievementPoints,
	GetAchievementLink = _GetAchievementLink,
}

function addon:OnInitialize()
	addon.db = LibStub("AceDB-3.0"):New(addonName .. "DB", AddonDB_Defaults)
	
	DataStore:RegisterModule(addonName, addon, PublicMethods)
	DataStore:SetCharacterBasedMethod("GetAchievementInfo")
	DataStore:SetCharacterBasedMethod("GetCriteriaInfo")
	DataStore:SetCharacterBasedMethod("GetNumAchievements")
	DataStore:SetCharacterBasedMethod("GetNumCompletedAchievements")
	DataStore:SetCharacterBasedMethod("GetNumAchievementPoints")
	DataStore:SetCharacterBasedMethod("GetAchievementLink")
end

function addon:OnEnable()
	addon:RegisterEvent("PLAYER_ALIVE")
	addon:RegisterEvent("ACHIEVEMENT_EARNED")
end

function addon:OnDisable()
    CancelAchievementScan()
	addon:UnregisterEvent("PLAYER_ALIVE")
	addon:UnregisterEvent("ACHIEVEMENT_EARNED")
end


-- *** EVENT HANDLERS ***
function addon:PLAYER_ALIVE()
	ScanAllAchievements()
	ScanProgress()
	addon.ThisCharacter.guid = strsub(UnitGUID("player"), 3)	-- get rid at the 0x at the beginning of the string
end

function addon:ACHIEVEMENT_EARNED(event, id)
	if id then
        if thread then earnedDuringScan[id]=true end
		local _, _, _, achCompleted, month, day, year = GetAchievementInfo(id)
		ScanSingleAchievement(id, true, month, day, year)
		ScanProgress()
	end
end
