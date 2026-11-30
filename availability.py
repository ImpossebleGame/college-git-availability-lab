from argparse import ArgumentParser

def uptime_percent(total_minutes: float, downtime_minutes: float) -> float:
    if total_minutes <= 0 or not 0 <= downtime_minutes <= total_minutes:
        raise ValueError("Check the observation period and downtime.")
    return 100 * (total_minutes - downtime_minutes) / total_minutes

if __name__ == "__main__":
    parser = ArgumentParser(description="Calculate service uptime as a percentage.")
    parser.add_argument("total", type=float)
    parser.add_argument("downtime", type=float)
    args = parser.parse_args()
    print(f"{uptime_percent(args.total, args.downtime):.2f}%")