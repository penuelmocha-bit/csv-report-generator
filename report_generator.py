import csv

def generate_report(input_file, output_file):
    total = 0
    count = 0

    with open(input_file, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += int(row["sales"])
            count += 1

    average = total / count

    with open(output_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["total_sales", "average_sales"])
        writer.writerow([total, average])

    print("Report created:", output_file)

generate_report("sales.csv", "report.csv")