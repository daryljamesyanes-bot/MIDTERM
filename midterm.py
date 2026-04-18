while True:
    ign = input("Enter your In-Game Name (IGN) [or exit to stop]: ")
    if ign.lower() == "exit":
        print("Exiting program...")
        break
        
    rank = input("Enter your current rank: ")

    hero_list = ["Layla", "Tigreal", "Gusion", "Kagura", "Chuo"]
    print("==============================================")
    print("      MOBILE LEGEND -- HERO ROSTER            ")
    print("==============================================")
    for i in range(len(hero_list)):
        print(str(i + 1) + ". " + hero_list[i])

    all_matches = []
    wins = 0
    total_matches = 0

    for i in range(1, 5):
        print("\nMATCH #" + str(i))
        choice = int(input("Enter Hero Number (1-5) or 0 to skip: "))

        if choice == 0:
            print("Match skipped.")
            continue

        if 1 <= choice <= 5:
            hero_name = hero_list[choice - 1]
            kills = int(input("Kills: "))
            deaths = int(input("Deaths: "))
            assists = int(input("Assists: "))
            result = input("Result (W/L): ").upper()


            if deaths == 0:
                calc_deaths = 1
            else:
                calc_deaths = deaths
            
            kda = (kills + assists) / calc_deaths
            total_matches += 1

            if kda >= 5 and result == "W":
                tag = "DOMINATION!"
                wins += 1
            elif kda >= 5 and result == "L":
                tag = "Carried Hard"
            elif kda < 5 and result == "W":
                tag = "Team Effort"
                wins += 1
            else:
                tag = "Better Luck Next Game"

            match_data = [i, hero_name, kda, result, tag]
            all_matches.append(match_data)

    if total_matches > 0:
        win_rate = int((wins / total_matches) * 100)
        
        best_match = all_matches[0]
        for m in all_matches:
            if m[2] > best_match[2]:
                best_match = m

        print("\n========================================")
        print("PLAYER LOG: " + ign + " | RANK: " + rank)
        print("========================================")
        
        for m in all_matches:
            kda_formatted = "{:.2f}".format(m[2])
            print("Match " + str(m[0]) + ": " + m[1] + " | KDA: " + kda_formatted + " | " + m[3] + " | " + m[4])

        print("----------------------------------------")
        print("Record: " + str(wins) + "W - " + str(total_matches - wins) + "L")
        print("Win Rate: " + str(win_rate) + "%")
        print("Best Match: Match " + str(best_match[0]) + " (" + best_match[1] + ")")
        print("========================================\n")
    else:
        print("No matches recorded for this session.")
