months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

while True:
    user_input = input("Date: ").strip()

    if "/" in user_input:
        try:
            parts = user_input.split("/")
            if len(parts) == 3:
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year:04}-{month:02}-{day:02}")
                    break
        except ValueError:
            pass

    elif "," in user_input:
        try:
            # Split into month+day and year
            parts = user_input.split(",")
            if len(parts) == 2:
                year = int(parts[1].strip())

                # Split month name and day number
                month_day = parts[0].strip().split(" ")
                if len(month_day) == 2:
                    month_name = month_day[0].title()
                    day = int(month_day[1])

                    if month_name in months and 1 <= day <= 31:
                        month = months.index(month_name) + 1
                        print(f"{year:04}-{month:02}-{day:02}")
                        break
        except ValueError:
            pass


"""
       [ Start ]
           │
           ▼
┌──────────────────────┐
│  Prompt for Input    │◄────────────────────────┐
└──────────────────────┘                         │
           │                                     │
     Does it have "/"? ───(Yes)───► [Split by /] │
           │                            │        │
          (No)                    Are values     │
           │                      valid (1-31)?  │
           ▼                            │        │
     Does it have ","? ───(No)──────────┼────────┘
           │                            │(Yes)
         (Yes)                          ▼
           │                     [Print ISO Date]
           ▼                            │
    [Split by Comma]                    ▼
           │                         [ Exit ]
    [Split by Space]                    ▲
           │                            │
      Are Month Name                    │
    & Day (1-31) Valid? ──(Yes)─────────┘
           │
          (No)
           │
           └─────────────────────────────────────┘
"""