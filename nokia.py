choice = int(input("MAIN MENU:\n"
                   "1. Phonebook\n"
                   "2. Messages\n"
                   "3. Chat\n"
                   "4. Call Register\n"
                   "5. Tones\n"
                   "6. Settings\n"
                   "7. Call Divert\n"
                   "8. Games\n"
                   "9. Calculator\n"
                   "10. Reminders\n"
                   "11. Clock\n"
                   "12. Profiles\n"
                   "13. SIM Services\n"
                   "Enter your choice: "))


menu = ""

if choice == 1:
    menu = "PHONEBOOK_MENU"
    print("Current menu:", menu)
    print("Options:\n1. Search\n2. Add Name\n3. Erase\n4. Edit\n5. Assign Tone")

else:
    if choice == 2:
        menu = "MESSAGES_MENU"
        print("Current menu:", menu)
        print("Options:\n1. Write Message\n2. Inbox\n3. Outbox\n4. Templates\n5. Smileys")

    else:
        if choice == 3:
            menu = "CHAT"
            print("Current menu:", menu)

        else:
            if choice == 4:
                menu = "CALL_REGISTER"
                print("Current menu:", menu)

            else:
                if choice == 5:
                    menu = "TONES"
                    print("Current menu:", menu)

                else:
                    if choice == 6:
                        menu = "SETTINGS"
                        print("Current menu:", menu)

                    else:
                        if choice == 7:
                            menu = "CALL_DIVERT"
                            print("Current menu:", menu)

                        else:
                            if choice == 8:
                                menu = "GAMES"
                                print("Current menu:", menu)

                            else:
                                if choice == 9:
                                    menu = "CALCULATOR"
                                    print("Current menu:", menu)

                                else:
                                    if choice == 10:
                                        menu = "REMINDERS"
                                        print("Current menu:", menu)

                                    else:
                                        if choice == 11:
                                            menu = "CLOCK"
                                            print("Current menu:", menu)

                                        else:
                                            if choice == 12:
                                                menu = "PROFILES"
                                                print("Current menu:", menu)

                                            else:
                                                if choice == 13:
                                                    menu = "SIM_SERVICES"
                                                    print("Current menu:", menu)

                                                else:
                                                    print("Invalid selection")