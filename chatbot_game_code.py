print("🌙 WELCOME TO THE SHADOW FOREST ADVENTURE!")
print("Your journey begins now...\n")

choice1 = input("You wake up at the edge of a dark forest. Do you ENTER or RUN away? ").lower()

if choice1 == "enter":
    print("\nYou step inside… The forest is silent.")
    choice2 = input("You see two paths. LEFT (bright) or RIGHT (dark)? ").lower()

    if choice2 == "left":
        print("\nThe bright path leads to an old wooden bridge.")
        choice3 = input("Cross the BRIDGE or go BACK? ").lower()

        if choice3 == "bridge":
            print("\nThe bridge cracks… but you make it across.")
            choice4 = input("You see a cottage. KNOCK or IGNORE? ").lower()

            if choice4 == "knock":
                print("\nAn old woman opens the door.")
                choice5 = input("She asks for help. HELP her or LEAVE? ").lower()

                if choice5 == "help":
                    print("\nShe gives you a glowing stone for helping.")
                    choice6 = input("Keep STONE or THROW it? ").lower()

                    if choice6 == "stone":
                        print("\nThe stone lights up the woods ahead.")
                        choice7 = input("You see a cave. ENTER or AVOID? ").lower()

                        if choice7 == "enter":
                            print("\nInside the cave, a huge wolf stares at you.")
                            choice8 = input("Use STONE or RUN? ").lower()

                            if choice8 == "stone":
                                print("\nThe stone calms the wolf. It becomes your guardian.")
                                choice9 = input("Ride the WOLF or WALK? ").lower()

                                if choice9 == "wolf":
                                    print("\nThe wolf takes you to a hidden temple.")
                                    choice10 = input("Enter TEMPLE or CAMP outside? ").lower()

                                    if choice10 == "temple":
                                        print("\nInside is a golden crown.")
                                        choice11 = input("Wear CROWN or LEAVE it? ").lower()

                                        if choice11 == "crown":
                                            print("\nYou become the ruler of the Shadow Forest. ✨")
                                            print("🏆 **ENDING: THE FOREST KING/QUEEN**")
                                        else:
                                            print("\nYou walk away quietly, leaving the treasure.")
                                            print("🏆 **ENDING: THE HUMBLE TRAVELER**")

                                    else:
                                        print("\nYou rest and wake up safe.")
                                        print("🏆 **ENDING: PEACEFUL SURVIVOR**")

                                else:
                                    print("\nYou walk and reach a river.")
                                    choice10b = input("Build RAFT or SWIM? ").lower()

                                    if choice10b == "raft":
                                        print("\nYou cross safely and escape the forest.")
                                        print("🏆 **ENDING: THE BUILDER**")
                                    else:
                                        print("\nThe current pulls you under…")
                                        print("💀 **ENDING: BAD CHOICE**")

                            else:
                                print("\nYou run but fall into a pit.")
                                print("💀 **ENDING: TRAP IN THE DARK**")

                        else:
                            print("\nYou avoid the cave and find the forest exit.")
                            print("🏆 **ENDING: SAFE TRAVELER**")

                    else:
                        print("\nYou throw the stone. It breaks… the forest turns dark.")
                        choice7b = input("Run FORWARD or BACK? ").lower()

                        if choice7b == "forward":
                            print("\nYou trip and wolves surround you.")
                            print("💀 **ENDING: LOST IN SHADOWS**")
                        else:
                            print("\nYou escape barely.")
                            print("🏆 **ENDING: LUCKY ESCAPE**")

                else:
                    print("\nYou leave the cottage. A storm starts.")
                    choice6b = input("Hide under TREE or RUN? ").lower()

                    if choice6b == "tree":
                        print("\nLightning strikes the tree.")
                        print("💀 **ENDING: BAD HIDING SPOT**")
                    else:
                        print("\nYou run and reach safety.")
                        print("🏆 **ENDING: FAST THINKER**")

            else:
                print("\nYou ignore it and keep walking.")
                choice5b = input("Follow a RIVER or climb a HILL? ").lower()

                if choice5b == "river":
                    print("\nThe river leads to a safe village.")
                    print("🏆 **ENDING: THE WANDERER**")
                else:
                    print("\nFrom the hill you see the exit.")
                    print("🏆 **ENDING: THE SCOUT**")

        else:
            print("\nYou return to the fork and choose the dark path instead.")
            choice4b = input("Continue FORWARD or TURN back? ").lower()

            if choice4b == "forward":
                print("\nA shadow follows you...")
                choice5c = input("Fight or RUN? ").lower()

                if choice5c == "fight":
                    print("\nYou defeat it! You're brave.")
                    print("🏆 **ENDING: SHADOW SLAYER**")
                else:
                    print("\nIt catches you.")
                    print("💀 **ENDING: SHADOW HUNTED**")

            else:
                print("\nYou walk back and escape the forest.")
                print("🏆 **ENDING: SAFE RETURN**")

    else:
        print("\nThe dark path swallows you in silence.")
        choice3c = input("Light a TORCH or WALK blindly? ").lower()

        if choice3c == "torch":
            print("\nThe torch scares away creatures and you escape.")
            print("🏆 **ENDING: SMART SURVIVOR**")
        else:
            print("\nYou fall into a hidden pit.")
            print("💀 **ENDING: DARKNESS FALLS**")

else:
    print("\nYou run away safely… but your adventure never begins.")
    print("🏆 **ENDING: THE COWARD**")
