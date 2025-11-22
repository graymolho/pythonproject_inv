    # Old RPG Inventory System by Graham Molho
    #### Video Demo:  https://youtu.be/MiWm0Llz2Fw
    #### Description:

The basic goal here was to create a video game inventory system a la 1990's RPGs. I specifically based this off of Blue Byte's 1995 MS-DOS game Albion.  All of the character/item names, and their stats, are meant to match that game as closely as I could figure out.

Broad overview:
The first thing that this program loads up is the menu() fucntion, which allows basically two options: "new" and "load".  "New" creates a new character, based on four pre-generated templates (taken from the game). "Load" attemts to load a previously saved character; more on that later.  In either event, it then dumps you in the charMenu() function. The charMenu() function first prints a character sheet so you can see what is going on.  Character stats are on the left; equipped items on the right; list of items in inventory on the bottom.  All this is generated in the "Character" class, with some assistance from the "Item" class.  Pre-generated characters have their stats hard coded and inventory items pulled from the csv file "basicInv.csv". In charMenu() you can equip or unquip items, and the sheet will change accordingly.  Namely: atk/def may change, weight of inventory items may change, and character stats might change (if item is magical or something). You can also "save", which dumps the info into three (sorry, i didn’t know how to get it all in one) csv files.  Load (from above) accesses these csv files so that changes made can persist across sessions.

Detail, section by section, from the top:
Inventory.py:
So, first we have some variables that I was having persistant trouble making persist arcross the various sections of the program. currentInv is a list of class Item objects that tracks everything sitting in the --Inventory-- section of the character sheet.  equippedInv is a dict that stores the class Item objects that are equipped to the char. Uses None where nothing equipped. activeChar is a variable to store the class Character object that is being worked on at the time.
Then we have the Character class.  invKey relates to the basicInv.csv (where I store all the possible items) and is an attempt to not have to keep typing out full names for the equipped slots. Then we have all the varables that represent the stats and such that have to be (mostly) included when the class is called.  There is a lot of short hand there but some of the more obscure ones are l_p = life points, s_p is spell points, m_r and m_t are magic resistant and talent respectively, etc. Then we have my wacky string override which I am using as the character sheet. It is very unwieldy and not friendly to asjustment haha. Hopefully it works on your end.  THen we have a bunch of fucntions to do various things to the variables that appear in the character sheet. There are descriptions mostly in there already, so I will save some space here and direct you there for individual explanations.
Then we have the Item class. Very straight forward, just a bunch of varables for the item stats and a print override.
Save and Load are my janky attempts at file handling and csv writing/reading. FIngers crossed they work; exact spelling required for load haha.
retEquItemName is seperated out like this only becuase i needed something additional to test.  Sorry/not sorry.
Lastly we have menu and charMenu, which, as noted above, menu is the broader one you first see, and then charMenu zooms in and fiddles with a particular activeChar.

I guess that’s pretty much it.  Took me forever and I hope it works on your end!!

