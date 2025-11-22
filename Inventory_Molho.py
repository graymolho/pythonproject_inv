import sys
import re
import csv
import os

#trying to fix issues by making these variables global
currentInv = []
equippedInv = {
        "head":None,
        "neck":None,
        "torso":None,
        "left arm":None,
        "right arm":None,
        "left ring":None,
        "right ring":None,
        "feet":None,
        "tail":None,
    }
activeChar = None

#custom class "Character"
class Character:
    global currentInv
    global equippedInv

    invKey = {
        "head":"he",
        "neck":"ne",
        "torso":"to",
        "left arm":"la",
        "right arm":"ra",
        "left ring":"lr",
        "right ring":"rr",
        "feet":"fe",
        "tail":"ta",
    }

    def __init__(self, name, l_p, s_p, str, int, dex, spd, sta, luc, m_r, m_t, clo, lon, cri, lock, type):
        self.name = name
        self.l_p = l_p
        self.s_p = s_p
        self.str = str
        self.int = int
        self.dex = dex
        self.spd = spd
        self.sta = sta
        self.luc = luc
        self.m_r = m_r
        self.m_t = m_t
        self.clo = clo
        self.lon = lon
        self.cri = cri
        self.lock = lock
        self.gold = 0
        self.rations = 0
        self.type = type

    def __str__(self):

        return f"""
        +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        |             --{self.name}--
        |   --Attributes-- |      --Equipped--
        |  L_P {self.equSTATCalc("l_p"):>3d} | S_P {self.equSTATCalc("s_p"):>3d} |      Head: {retEquItemName("head")}
        |  STR {self.equSTATCalc("str"):>3d} | STA {self.equSTATCalc("sta"):>3d} |      Neck: {retEquItemName("neck")}
        |  INT {self.equSTATCalc("int"):>3d} | LUC {self.equSTATCalc("luc"):>3d} |      Torso: {retEquItemName("torso")}
        |  DEX {self.equSTATCalc("dex"):>3d} | M-R {self.equSTATCalc("m_r"):>3d} |      Right Arm: {retEquItemName("right arm")}
        |  SPD {self.equSTATCalc("spd"):>3d} | M-T {self.equSTATCalc("m_t"):>3d} |      Right Ring: {retEquItemName("right ring")}
        |                    |      Left Arm: {retEquItemName("left arm")}
        |  --Skills--        |      Left Ring: {retEquItemName("left ring")}
        |  CLO {self.equSTATCalc("clo"):>3d}           |      Feet: {retEquItemName("feet")}
        |  LON {self.equSTATCalc("lon"):>3d}           |      Tail: {retEquItemName("tail")}
        |  CRI {self.equSTATCalc("cri"):>3d}           |
        |  LOK {self.equSTATCalc("lock"):>3d}           |      [Atk:{self.equAttackCalc():>3d}]                [Def:{self.equProtCalc():>3d}]
        |+~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        |  --Inventory--
        |  {self.invList()}
        |
        |   [Weight:{self.invWeightCalc()}kg]  [Gold:{self.gold:>3d}]  [Rations:{self.rations:>3d}]
        +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        """

    def generateBasicInv(self):
        """
        opens the basicInv.csv file and then reads all the lines to create a list of dicts with all the info for class Item (basicInv)
        then takes list basicInv and adds to the pre-existing list currentInv new class Item for each dict entry in basicInv
        also sets a starting gold and ration value

        :return: nothing
        """

        basicInv = []
        #print(os.getcwd())
        with open(r"basicInv.csv") as file:
            reader = csv.DictReader(file)
            for row in reader:
                basicInv.append(row)

        for item in basicInv:
            currentInv.append(Item(item["sh_name"], item["full_name"], int(item["wt"]), int(item["dam"]), int(item["prot"]),
                                        float(item["price"]), item["stat1"], item["mod1"], item["stat2"], item["mod2"], item["stat3"], item["mod3"],
                                        item["stat4"], item["mod4"], item["spell"], item["cur_chrg"], item["max_chrg"],item["type"],item["slot"]))

        self.gold = 10
        self.rations = 25


    def findItemInv(self, name):
        """
        this is for the equip funtion below.  basically either finds the item with full_name matching the string entered or returns valueerror

        :param name: full_name of item searching for
        :type name: string
        :raise ValueError: when no item has full_name matching the string entered
        :return: index of item in currentInv
        :rtype: int
        """
        for index, x in enumerate(currentInv):
            if x.full_name == name:
                return index
        return ValueError

    def equip(self, name, slot):
        """
        'equips' item class object into the equippedInv dict

        :param [name]: full_name of item searching for
        :type [name]: string
        :param [slot]: inventory space to add too
        :type [slot]: string
        """
        i = self.findItemInv(name)
        #check if "i" is int and not ValueError
        if isinstance(i, int):
            #check to see if item can be equipped iskai/human
            #print(currentInv[i].type)
            if (self.type in currentInv[i].type) and (self.invKey[slot] in currentInv[i].slot):
                #check to see if item already there; unequip if so
                if equippedInv[slot] != None:
                    self.unequip(slot)
                equippedInv[slot] = currentInv.pop(i)
                print("Equipped!")
            else:
                print("Item cannot be equipped by this character")
        else:
            print("Item not found.")

    def unequip(self, slot):
        """
        'unequips' item class object from the equippedInv dict

        :param [slot]: inventory space to add too
        :type [slot]: string
        """
        if equippedInv[slot] != None:
            currentInv.append(equippedInv[slot])
            equippedInv[slot] = None
        else:
            print("No item in equip slot.")

    def invList(self):
        """
        returns a list of names of all items in inventory for printing

        :return: list of full_name attributes for all items in the currentInv list
        :rtype: list
        """
        global currentInv
        #inv_names_list = []
        outputString = ""
        count = 0
        len1 = len(currentInv)
        for x in currentInv:
            #inv_names_list.append(x.full_name)
            if (count%4 == 0) and (count != 0):
                outputString += "\n        |  "
            outputString += f"{x.full_name}".title()
            if count < len1-1:
                outputString += " ~ "
            count+=1
        return outputString


    def invWeightCalc(self):
        """
        returns an int for the inv weight

        :return: weight of all items in inv /1000 for kg b/c items are in inv as grams
        :rtype: int
        """
        global currentInv
        self.weight = 0
        for x in currentInv:
            self.weight += x.wt
        return (self.weight/1000)

    def equAttackCalc(self):
        """
        calcs attack value from equipped items

        :return: total attack value from equipped items
        :rtype: int
        """
        self.attack = 0
        for x in equippedInv.values():
            if x != None:
                self.attack += int(x.dam)
        return self.attack

    def equProtCalc(self):
        """
        calcs defense value from equipped items

        :return: total def value from equipped items
        :rtype: int
        """
        self.prot = 0
        for x in equippedInv.values():
            if x != None:
                self.prot += int(x.prot)
        return self.prot

    def equSTATCalc(self, stat):
        """
        calcs current stat value from equipped items

        :param [stat]: stat to calc
        :type [stat]: string
        :return: total life points value from equipped items
        :rtype: int
        """
        self.n = getattr(self, stat)
        #run through the equippedInv dict
        for x in equippedInv.values():
            #make sure the slot is not empty
            if x != None:
                for i in range(3):
                    if getattr(x, f"stat{i+1}") == stat:
                        self.n += int(getattr(x, f"mod{i+1}"))
        return self.n



class Item:
    def __init__(self, sh_name, full_name, wt, dam, prot, price, stat1, mod1, stat2, mod2, stat3, mod3, stat4, mod4, spell, cur_chrg, max_chrg, type, slot):
        self.sh_name = sh_name
        self.full_name = full_name
        self.wt = wt
        self.dam = dam
        self.prot = prot
        self.price = price
        self.stat1 = stat1
        self.mod1 = mod1
        self.stat2 = stat2
        self.mod2 = mod2
        self.stat3 = stat3
        self.mod3 = mod3
        self.stat4 = stat4
        self.mod4 = mod4
        self.spell = spell
        self.cur_chrg = cur_chrg
        self.max_chrg = max_chrg
        self.type = type
        self.slot = slot


    def __str__(self):
        return f"[{self.full_name}]"

def save(activeChar, saveFileName):
    """
    saves currentInv and equippedInv in CSV file for loading later
    also save name and stats
    """

    #name and stats first
    with open(f"{saveFileName}Stats.csv", "w", newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["name","l_p","s_p","str","int","dex","spd","sta","luc","m_r","m_t","clo","lon","cri","lock","type","gold","rati"])
        writer.writerow([activeChar.name,activeChar.l_p,activeChar.s_p,activeChar.str,activeChar.int,activeChar.dex,activeChar.spd,activeChar.sta,activeChar.luc,activeChar.m_r,activeChar.m_t,activeChar.clo,activeChar.lon,activeChar.cri,activeChar.lock,activeChar.type,activeChar.gold,activeChar.rations])
    #currentInv
    with open(f"{saveFileName}CInv.csv", "w", newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["sh_name","full_name","wt","dam","prot","price","stat1","mod1","stat2","mod2","stat3","mod3","stat4","mod4","spell","cur_chrg","max_chrg","type","slot"])
        for x in currentInv:
            writer.writerow([x.sh_name,x.full_name,x.wt,x.dam,x.prot,x.price,x.stat1,x.mod1,x.stat2,x.mod2,x.stat3,x.mod3,x.stat4,x.mod4,x.spell,x.cur_chrg,x.max_chrg,x.type,x.slot])
    #equippedInv
    with open(f"{saveFileName}EInv.csv", "w", newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["CurSlot","sh_name","full_name","wt","dam","prot","price","stat1","mod1","stat2","mod2","stat3","mod3","stat4","mod4","spell","cur_chrg","max_chrg","type","slot"])
        for item in equippedInv:
            if (equippedInv[item] != None):
                writer.writerow([item,equippedInv[item].sh_name,equippedInv[item].full_name,equippedInv[item].wt,equippedInv[item].dam,equippedInv[item].prot,equippedInv[item].price,equippedInv[item].stat1,equippedInv[item].mod1,equippedInv[item].stat2,equippedInv[item].mod2,equippedInv[item].stat3,equippedInv[item].mod3,equippedInv[item].stat4,equippedInv[item].mod4,equippedInv[item].spell,equippedInv[item].cur_chrg,equippedInv[item].max_chrg,equippedInv[item].type,equippedInv[item].slot])

def load(loadFileName):
    global activeChar
    global currentInv
    global equippedInv
    #create char with stats
    with open(f"{loadFileName}Stats.csv") as file:
        loadstats = []
        reader = csv.DictReader(file)
        for row in reader:
            loadstats.append(row)

    activeChar = Character(name=loadstats[0]["name"], l_p=int(loadstats[0]["l_p"]), s_p=int(loadstats[0]["s_p"]), str=int(loadstats[0]["str"]), int=int(loadstats[0]["int"]), dex=int(loadstats[0]["dex"]), spd=int(loadstats[0]["spd"]), sta=int(loadstats[0]["sta"]), luc=int(loadstats[0]["luc"]), m_r=int(loadstats[0]["m_r"]), m_t=int(loadstats[0]["m_t"]), clo=int(loadstats[0]["clo"]), lon=int(loadstats[0]["lon"]), cri=int(loadstats[0]["cri"]), lock=int(loadstats[0]["lock"]), type=(loadstats[0]["type"]))
    activeChar.gold = int(loadstats[0]["gold"])
    activeChar.rations = int(loadstats[0]["rati"])
    #load in currentInv = []
    basicInv = []
        #print(os.getcwd())
    with open(f"{loadFileName}CInv.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            basicInv.append(row)

    for item in basicInv:
        currentInv.append(Item(item["sh_name"], item["full_name"], int(item["wt"]), int(item["dam"]), int(item["prot"]),
                                    float(item["price"]), item["stat1"], item["mod1"], item["stat2"], item["mod2"], item["stat3"], item["mod3"],
                                    item["stat4"], item["mod4"], item["spell"], item["cur_chrg"], item["max_chrg"],item["type"],item["slot"]))

    #load in equippedInv
    '''
    equippedInv = {
        "head":None,
        "neck":None,
        "torso":None,
        "left arm":None,
        "right arm":None,
        "left ring":None,
        "right ring":None,
        "feet":None,
        "tail":None,
    }'''
    #
    tempInv = []
    with open(f"{loadFileName}EInv.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tempInv.append(row)

    for item in tempInv:
        equippedInv[item["CurSlot"]] = Item(item["sh_name"], item["full_name"], int(item["wt"]), int(item["dam"]), int(item["prot"]),float(item["price"]), item["stat1"], item["mod1"], item["stat2"], item["mod2"], item["stat3"], item["mod3"],item["stat4"], item["mod4"], item["spell"], item["cur_chrg"], item["max_chrg"],item["type"],item["slot"])


#i need a third custom funtion to test and i dont know how i would test the two after this (the menus) so here is a lame one, sorry!
def retEquItemName(slot):
        """
        just need a way to cap the item title

        :return: cap'd item title
        """
        return f"{equippedInv[slot]}".title()

def charMenu():
    global activeChar
    global currentInv
    global equippedInv
    print(activeChar)
    print("List of commands: \n(P)rint\n(E)quip\n(U)nequip\n(S)ave\n(M)ain Menu")
    while True:
        c_input = input("-> ").lower().strip()
        #print character sheet
        if (c_input == "print") or (c_input == "p"):
            print(activeChar)
        #equip
        elif (c_input == "equip") or (c_input == "e"):
            i_input = input("Enter item name: ").lower().strip()
            if activeChar.findItemInv(i_input) != ValueError:
                s_input = input("Enter equip slot:\n[Possible equip slots: Head, Neck, Torso, Left Arm, Right Arm, Left Ring, Right Ring, Feet, Tail]\n-> ").lower().strip()
                equList = ["head", "neck", "torso", "left arm", "right arm", "left ring", "right ring", "feet", "tail"]
                if s_input in equList:
                    activeChar.equip(i_input, s_input)
                    print(activeChar)
                else:
                    print("Error! (equslot)")
            else:
                print("Error! (item)")
        #unequip
        elif (c_input == "unequip") or (c_input == "u"):
            s_input = input("Enter equip slot:\n[Possible equip slots: Head, Neck, Torso, Left Arm, Right Arm, Left Ring, Right Ring, Feet, Tail]\n-> ").lower().strip()
            try:
                activeChar.unequip(s_input)
                print("Unequipped!")
                print(activeChar)
            except:
                print("Error!")
        #save
        elif (c_input == "save") or (c_input == "s"):
            saveFileName = input("Enter name of save file: ")
            save(activeChar, saveFileName)
            print("Saved!")
        #main menu
        elif (c_input == "main menu") or (c_input == "menu") or (c_input == "m"):
            print("Returning to main menu.")
            break
        #quit
        elif (c_input == "quit") or (c_input == "exit") or (c_input == "e") or (c_input == "q"):
            sys.exit("Bye!")

def menu():
    global activeChar
    global currentInv
    global equippedInv

    while True:
        print("Main Menu")
        print("List of commands: \n(N)ew\n(L)oad\n(Q)uit\n(E)xit")
        userInput = input("Enter command: ").lower().strip()

        #new
        if (userInput == "new") or (userInput == "n"):
            print("new")
            #choose premade template
            print("Choose a new character:\nMellthas(M)\nTom(T)\nDrirr(D)\nSira(S)")
            n_input = input("-> ").lower().strip()
            if re.search(r"^mellthas|m|tom|t|drirr|d|sira|s$", n_input):
                if (n_input == "mellthas") or (n_input == "m"):
                    activeChar = Character(name="Mellthas", l_p=80, s_p=80, str=39, int=60, dex=22, spd=43, sta=43, luc=5, m_r=5, m_t=80, clo=60, lon=30, cri=0, lock=20, type="h")
                    activeChar.generateBasicInv()
                    print("Mellthas template generated!")
                elif (n_input == "tom") or (n_input == "t"):
                    activeChar = Character(name="Tom", l_p=100, s_p=0, str=42, int=50, dex=40, spd=20, sta=32, luc=10, m_r=0, m_t=0, clo=50, lon=20, cri=0, lock=0, type="h")
                    activeChar.generateBasicInv()
                    print("Tom template generated!")
                elif (n_input == "drirr") or (n_input == "d"):
                    activeChar = Character(name="Drirr", l_p=70, s_p=0, str=30, int=40, dex=60, spd=56, sta=30, luc=20, m_r=5, m_t=0, clo=80, lon=50, cri=2, lock=0, type="i")
                    activeChar.generateBasicInv()
                    print("Drirr template generated!")
                elif (n_input == "sira") or (n_input == "s"):
                    activeChar = Character(name="Sira", l_p=55, s_p=100, str=39, int=55, dex=58, spd=59, sta=35, luc=8, m_r=20, m_t=85, clo=30, lon=50, cri=0, lock=20, type="i")
                    activeChar.generateBasicInv()
                    print("Sira template generated!")
                else:
                    print("oops?")
                    sys.exit("Bye!")
                #open new mod menu with all the relevant options
                charMenu()

            elif (n_input == "quit") or (n_input == "exit") or (n_input == "e") or (n_input == "q"):
                sys.exit("Bye!")

            else:
                print("Character not recognised; returning to main menu.")


        #load
        elif (userInput == "load") or (userInput == "l"):
            loadFileName = input("Enter name of save file: ")
            load(loadFileName)
            charMenu()

        #help
        elif (userInput == "help") or (userInput == "h"):
            ...
            print("The following commands are available: \n(N)ew\n(L)oad\n(Q)uit\n(E)xit")
            print("Enter command: ")

        #quit or exit
        elif (userInput == "quit") or (userInput == "exit") or (n_input == "e") or (n_input == "q"):
            sys.exit("Bye!")

        #command not reconized
        else:
            print("Command not recognized. Type HELP for list of currently available commands.")

def main():

    menu()


if __name__ == "__main__":
    main()
