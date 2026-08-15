import csv, sys

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")

with open(sys.argv[1]) as input:
    read = csv.DictReader(input)
    with open(sys.argv[2], "w") as output:
        write = csv.DictWriter(output, fieldnames=["first", "last", "house"])
        write.writeheader()
        for row in read:
            last, first = row["name"].split(",")
            write.writerow({
                "first": first.strip(),
                "last": last.strip(),
                "house": row["house"]
            })