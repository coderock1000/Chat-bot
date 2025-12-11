from colorama import Fore, Style, init
init(autoreset=True)

def green(t): return Fore.GREEN + t + Style.RESET_ALL
def red(t): return Fore.RED + t + Style.RESET_ALL
def yellow(t): return Fore.YELLOW + t + Style.RESET_ALL
def cyan(t): return Fore.CYAN + t + Style.RESET_ALL
def magenta(t): return Fore.MAGENTA + t + Style.RESET_ALL
def bold(t): return Style.BRIGHT + t + Style.RESET_ALL


print(magenta("🌙 WELCOME TO THE SHADOW FOREST ADVENTURE!"))
print("Your journey begins now...\n")

choice1 = input(cyan("You wake up at the edge of a dark forest. Do you ENTER or RUN away? ")).lower()

if choice1 == "enter":
    print("\nYou step inside… " + cyan("The forest is silent."))
    choice2 = input(yellow("You see two paths. LEFT (bright) or RIGHT (dark)? ")).lower()

    if choice2 == "left":
        print("\nThe bright path leads to an old wooden bridge.")
        choice3 = input(yellow("Cross the BRIDGE or go BACK? ")).lower()

        if choice3 == "bridge":
            print("\nThe bridge cracks… but you make it across.")
            choice4 = input(cyan("You see a cottage. KNOCK or IGNORE? ")).lower()

            if choice4 == "knock":
                print("\nAn old woman opens the door.")
                choice5 = input(yellow("She asks for help. HELP her or LEAVE? ")).lower()

                if choice5 == "help":
                    print("\nShe gives you a " + magenta("glowing stone") + " for helping.")
                    choice6 = input(cyan("Keep STONE or THROW it? ")).lower()

                    if choice6 == "stone":
                        print("\nThe stone lights up the woods ahead.")
                        choice7 = input(yellow("You see a cave. ENTER or AVOID? ")).lower()

                        if choice7 == "enter":
                            print("\nInside the cave, a huge wolf stares at you.")
                            choice8 = input(cyan("Use STONE or RUN? ")).lower()

                            if choice8 == "stone":
                                print("\nThe stone calms the wolf. " + green("It becomes your guardian."))
                                choice9 = input(yellow("Ride the WOLF or WALK? ")).lower()

                                if choice9 == "wolf":
                                    print("\nThe wolf takes you to a hidden temple.")
                                    choice10 = input(cyan("Enter TEMPLE or CAMP outside? ")).lower()

                                    if choice10 == "temple":
                                        print("\nInside is a golden crown.")
                                        choice11 = input(yellow("Wear CROWN or LEAVE it? ")).lower()

                                        if choice11 == "crown":
                                            print("\nYou become the " + green("ruler of the Shadow Forest. ✨"))
                                            print(bold("🏆 ENDING: THE FOREST KING/QUEEN"))
                                            final_ending = "king"
                                        else:
                                            print("\nYou walk away quietly.")
                                            print(green("🏆 ENDING: THE HUMBLE TRAVELER"))
                                            final_ending = "other"

                                    else:
                                        print("\nYou rest and wake up safe.")
                                        print(green("🏆 ENDING: PEACEFUL SURVIVOR"))
                                        final_ending = "other"

                                else:
                                    print("\nYou walk and reach a river.")
                                    choice10b = input(cyan("Build RAFT or SWIM? ")).lower()

                                    if choice10b == "raft":
                                        print("\nYou cross safely and escape the forest.")
                                        print(green("🏆 ENDING: THE BUILDER"))
                                        final_ending = "other"
                                    else:
                                        print("\nThe current pulls you under…")
                                        print(red("💀 ENDING: BAD CHOICE"))
                                        final_ending = "other"

                            else:
                                print("\nYou run but fall into a pit.")
                                print(red("💀 ENDING: TRAP IN THE DARK"))
                                final_ending = "other"

                        else:
                            print("\nYou avoid the cave and find the forest exit.")
                            print(green("🏆 ENDING: SAFE TRAVELER"))
                            final_ending = "other"

                    else:
                        print("\nYou throw the stone. It breaks… the forest turns dark.")
                        choice7b = input(yellow("Run FORWARD or BACK? ")).lower()

                        if choice7b == "forward":
                            print("\nYou trip and wolves surround you.")
                            print(red("💀 ENDING: LOST IN SHADOWS"))
                            final_ending = "other"
                        else:
                            print("\nYou escape barely.")
                            print(green("🏆 ENDING: LUCKY ESCAPE"))
                            final_ending = "other"

                else:
                    print("\nYou leave the cottage. A storm starts.")
                    choice6b = input(cyan("Hide under TREE or RUN? ")).lower()

                    if choice6b == "tree":
                        print("\nLightning strikes the tree.")
                        print(red("💀 ENDING: BAD HIDING SPOT"))
                        final_ending = "other"
                    else:
                        print("\nYou run and reach safety.")
                        print(green("🏆 ENDING: FAST THINKER"))
                        final_ending = "other"

            else:
                print("\nYou ignore it and keep walking.")
                choice5b = input(yellow("Follow a RIVER or climb a HILL? ")).lower()

                if choice5b == "river":
                    print("\nThe river leads to a safe village.")
                    print(green("🏆 ENDING: THE WANDERER"))
                    final_ending = "other"
                else:
                    print("\nFrom the hill you see the exit.")
                    print(green("🏆 ENDING: THE SCOUT"))
                    final_ending = "other"

        else:
            print("\nYou return to the fork and choose the dark path instead.")
            choice4b = input(cyan("Continue FORWARD or TURN back? ")).lower()

            if choice4b == "forward":
                print("\nA shadow follows you...")
                choice5c = input(yellow("Fight or RUN? ")).lower()

                if choice5c == "fight":
                    print("\nYou defeat it!")
                    print(green("🏆 ENDING: SHADOW SLAYER"))
                    final_ending = "other"
                else:
                    print("\nIt catches you.")
                    print(red("💀 ENDING: SHADOW HUNTED"))
                    final_ending = "other"

            else:
                print("\nYou walk back and escape the forest.")
                print(green("🏆 ENDING: SAFE RETURN"))
                final_ending = "other"

    else:
        print("\nThe dark path swallows you in silence.")
        choice3c = input(cyan("Light a TORCH or WALK blindly? ")).lower()

        if choice3c == "torch":
            print("\nThe torch scares away creatures and you escape.")
            print(green("🏆 ENDING: SMART SURVIVOR"))
            final_ending = "other"
        else:
            print("\nYou fall into a hidden pit.")
            print(red("💀 ENDING: DARKNESS FALLS"))
            final_ending = "other"

else:
    print("\nYou run away safely… but your adventure never begins.")
    print(red("🏆 ENDING: THE COWARD"))
    final_ending = "other"



# ------------------------------------------------
# 🔥 SECRET EXTENSION (only for KING ENDING)
# ------------------------------------------------

if final_ending == "king":
    print(magenta("\n\n✨ A NEW CHAPTER UNLOCKS... ✨"))
    print("Because you became the Forest King/Queen, your story continues.\n")

    after_story = input(yellow("Do you want to CONTINUE your journey? (yes/no) ")).lower()

    if after_story == "yes":
        print("\n🌲 You wake up inside your forest throne room.")
        print("A messenger runs in, shaking...")

        choiceA = input(cyan("He warns of danger. INVESTIGATE or IGNORE? ")).lower()

        if choiceA == "investigate":
            print("\nYou ride out with your guards...")
            choiceB = input(yellow("You see glowing footprints. FOLLOW or WAIT? ")).lower()

            if choiceB == "follow":
                print("\nThey lead to a glowing ancient tree.")
                choiceC = input(cyan("Touch TREE or OBSERVE? ")).lower()

                if choiceC == "tree":
                    print("\nThe tree fills you with magic!")
                    choiceD = input(yellow("Use MAGIC for GOOD or POWER? ")).lower()

                    if choiceD == "good":
                        print("\nYou heal the entire forest.")
                        print(green("🏆 SECRET ENDING: THE FOREST GOD/GODDESS"))
                    else:
                        print("\nThe magic corrupts you.")
                        print(red("💀 SECRET ENDING: THE CURSED RULER"))

                else:
                    print("\nA hidden elf appears.")
                    choiceD = input(cyan("PEACE or DEMAND loyalty? ")).lower()

                    if choiceD == "peace":
                        print("\nThe elves ally with you.")
                        print(green("🏆 SECRET ENDING: ALLIANCE OF LIGHT"))
                    else:
                        print("\nThey curse your land.")
                        print(red("💀 SECRET ENDING: ELVEN CURSE"))

            else:
                print("\nA giant shadow beast emerges!")
                choiceC = input(yellow("FIGHT or NEGOTIATE? ")).lower()

                if choiceC == "fight":
                    print("\nYou slay the beast in a legendary battle!")
                    print(green("🏆 SECRET ENDING: BEASTSLAYER KING/QUEEN"))
                else:
                    print("\nThe beast respects your bravery.")
                    print(green("🏆 SECRET ENDING: WISE RULER"))

        else:
            print("\nYou relax in your throne room.")
            choiceB = input(cyan("A servant brings FOOD. EAT or REFUSE? ")).lower()

            if choiceB == "eat":
                print("\nThe food was poisoned...")
                print(red("💀 SECRET ENDING: BETRAYAL IN THE CASTLE"))
            else:
                print("\nYou avoid the poison and catch the traitor.")
                print(green("🏆 SECRET ENDING: THE UNCROWDED VICTOR"))

    else:
        print("\nYou retire peacefully.")
        print(green("🏆 ENDING: NEW LIFE BEGINS"))



# ------------------------------------------------
# 🔮 **TWO NEW SECRET ENDINGS**
# ------------------------------------------------

secret = input(yellow("\n(Whisper something to the forest… or press Enter): ")).lower()

# SECRET ENDING 1 → PRAY
if secret == "pray":
    print(magenta("\nThe forest freezes... Time stops."))
    print(magenta("A colossal shadow figure rises and kneels before you."))
    print(bold(magenta("\n🏆 SECRET ENDING: THE SHADOW GOD")))
    exit()

# SECRET ENDING 2 → WAKE UP
if secret == "wake up":
    print(cyan("\nYour eyes snap open..."))
    print(cyan("You're back at the forest entrance again."))
    print(cyan("No matter what you do… the loop continues."))
    print(bold(cyan("\n🏆 SECRET ENDING: TIME LOOP PRISONER")))
    exit()
