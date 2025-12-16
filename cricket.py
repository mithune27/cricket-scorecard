

team = input("Enter Batting Team Name: ")
overs = int(input("Enter number of overs: "))
while True:
    players = int(input("Enter number of players (min 2): "))
    if players >= 2:
        break
    print(" At least 2 players are required to start an innings.")


names = []
for i in range(players):
    names.append(input(f"Enter name of player {i+1}: "))

runs = {p: 0 for p in names}
balls = {p: 0 for p in names}
out = {p: False for p in names}

striker = names[0]
non_striker = names[1]
next_batter = 2

total_runs = 0
wickets = 0
legal_balls = 0

extras = {"WD": 0, "NB": 0, "LB": 0}
bowler_summary = []

def overs_fmt(b):
    return f"{b//6}.{b%6}"



for over in range(1, overs + 1):
    if wickets == players - 1:
        break

    bowler = input(f"\nEnter bowler for Over {over}: ")
    bowler_runs = 0
    bowler_wkts = 0
    balls_in_over = 0
    over_events = []

    print(f"Enter balls for Over {over} (space separated):")

    while balls_in_over < 6:
        deliveries = input().upper().split()

        for ball in deliveries:
            if balls_in_over == 6:
                break

            
            if ball in ("WD", "NB"):
                total_runs += 1
                bowler_runs += 1
                extras[ball] += 1
                over_events.append(ball)
                continue

            
            balls_in_over += 1
            legal_balls += 1
            balls[striker] += 1

            
            if ball == "WK":
                wickets += 1
                bowler_wkts += 1
                out[striker] = True
                over_events.append("W")

                if next_batter < players:
                    striker = names[next_batter]
                    next_batter += 1
                else:
                    break

    
            elif ball.startswith("LB"):
                lb = int(ball[2:])
                total_runs += lb
                bowler_runs += lb
                extras["LB"] += lb
                over_events.append(f"LB{lb}")

                if lb % 2 == 1:
                    striker, non_striker = non_striker, striker

            
            else:
                r = int(ball)
                runs[striker] += r
                total_runs += r
                bowler_runs += r
                over_events.append(str(r))

                if r % 2 == 1:
                    striker, non_striker = non_striker, striker

    
    striker, non_striker = non_striker, striker

    bowler_summary.append(
        (bowler, overs_fmt(6), bowler_runs, bowler_wkts)
    )

    print(
        f"{team} {total_runs}-{wickets} {overs_fmt(legal_balls)} | "
        f"{striker}* {runs[striker]}({balls[striker]})  "
        f"{non_striker} {runs[non_striker]}({balls[non_striker]}) | "
        f"{bowler} {bowler_wkts}-{bowler_runs} | "
        f"{' '.join(over_events)}"
    )



crr = round((total_runs / legal_balls) * 6, 2) if legal_balls else 0.0

print("\nFINAL SCORECARD")
print("-" * 70)
print(f"{'Player':<15}{'Runs':<10}{'Balls':<10}{'Status'}")
print("-" * 70)

for p in names:
    status = "out" if out[p] else "not out"
    print(f"{p:<15}{runs[p]:<10}{balls[p]:<10}{status}")

print("-" * 70)
print(f"Team   : {team}")
print(f"Score  : {total_runs}/{wickets}")
print(f"Overs  : {overs_fmt(legal_balls)}")
print(f"CRR    : {crr}")
print(
    f"Extras : WD={extras['WD']} NB={extras['NB']} LB={extras['LB']} "
    f"Total={extras['WD'] + extras['NB'] + extras['LB']}"
)

print("\nBOWLER SUMMARY")
print("-" * 40)
print(f"{'Bowler':<15}{'Overs':<8}{'Runs':<8}{'Wkts'}")
print("-" * 40)

for b in bowler_summary:
    print(f"{b[0]:<15}{b[1]:<8}{b[2]:<8}{b[3]}")
