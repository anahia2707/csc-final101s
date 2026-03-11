
import Binge_Class

time_of_recent_drink = []
all_students = []
drinker_students = []

# -------------------------
# Existing Functions (kept)
# -------------------------
def summary():
    for record in time_of_recent_drink:
        print(record)
    for students in all_students:
        print(students)
    for drinkers in drinker_students:
        print(drinkers)

def highest_incident_rate_recent():
    highest = 0
    for record in all_students:
        if record.percentage > highest:
            highest = record.percentage
    print("Highest Percentage is ", highest, " %")

    # FIXED MATH: percent of 1000, not 1000/percent
    per_thousand = round((highest / 100) * 1000)
    print("This means for every 1000 people,", per_thousand, "are affected by binge drinking")
    return highest, per_thousand  # RETURN added for testing/reporting

def most_likely():
    highest = 0
    best_record = None
    for record in time_of_recent_drink:
        if record.percentage > highest:
            highest = record.percentage
            best_record = record

    if best_record is None:
        print("No 'Recent' records found.")
        return None

    print("Of 2024,", best_record.group, "had the highest percentage with", best_record.percentage, "%")
    print(best_record)
    return best_record  # RETURN added for testing/reporting

def average_percentage():
    total_men = 0
    count_men = 0
    total_women = 0
    count_women = 0

    for record in time_of_recent_drink:
        if record.group == 'Cis Men':
            total_men += record.percentage
            count_men += 1
        else:
            total_women += record.percentage
            count_women += 1

    for student in all_students:
        if student.group == 'Cis Men':
            total_men += student.percentage
            count_men += 1
        else:
            total_women += student.percentage
            count_women += 1

    for drinkers in drinker_students:
        if drinkers.group == 'Cis Men':
            total_men += drinkers.percentage
            count_men += 1
        else:
            total_women += drinkers.percentage
            count_women += 1

    avg_men = round(total_men / float(count_men), 2) if count_men else 0.0
    avg_women = round(total_women / float(count_women), 2) if count_women else 0.0

    print("Mean percentage Women:", avg_women)
    print("Mean Percentage Men:", avg_men)

    return avg_women, avg_men  # RETURN added for testing/reporting


# -------------------------
# NEW: Dictionary Summary
# -------------------------
def dictionary_summary():
    """
    Uses dictionaries to summarize average percentage by group across all three lists.
    This satisfies the 'use dictionaries' requirement.
    """
    totals = {}
    counts = {}

    for record in (time_of_recent_drink + all_students + drinker_students):
        g = record.group
        totals[g] = totals.get(g, 0) + record.percentage
        counts[g] = counts.get(g, 0) + 1

    averages = {}
    for g in totals:
        averages[g] = round(totals[g] / counts[g], 2)

    print("\nDictionary Summary (Average % by Group):")
    for g in sorted(averages):
        print("-", g, ":", averages[g], "%")

    return averages


# -------------------------
# NEW: Social Responsibility Message
# -------------------------
def social_responsibility_message(top_record):
    if top_record is None:
        return "No recent binge drinking record found; cannot generate social responsibility message."

    msg = (
        "\nSocial Responsibility Reflection:\n"
        f"- The highest recent binge drinking percentage is in the group: {top_record.group} ({top_record.percentage}%).\n"
        "- Binge drinking is linked to injury, unsafe situations, and academic impacts.\n"
        "- This kind of analysis can support harm-reduction strategies like education, safe-ride programs,\n"
        "  and targeted outreach without judging students—just using data to improve campus safety.\n"
    )
    print(msg)
    return msg


# -------------------------
# NEW: Optional Report Output
# -------------------------
def write_report(filename, highest_info, avg_info, dict_info, top_recent, reflection_text):
    """
    Writes results to a text file (optional but good for grading).
    """
    with open(filename, "w") as f:
        f.write("Cal Poly SLO Binge Drinking Analysis Report\n")
        f.write("-----------------------------------------\n\n")

        highest_percent, per_thousand = highest_info
        f.write(f"Highest Percentage (Student category): {highest_percent}%\n")
        f.write(f"Estimated affected per 1,000: {per_thousand}\n\n")

        avg_women, avg_men = avg_info
        f.write(f"Mean percentage Women: {avg_women}%\n")
        f.write(f"Mean percentage Men: {avg_men}%\n\n")

        f.write("Dictionary Summary (Average % by Group):\n")
        for g in sorted(dict_info):
            f.write(f"- {g}: {dict_info[g]}%\n")

        f.write("\nMost likely group (Recent category):\n")
        if top_recent:
            f.write(str(top_recent) + "\n")
        else:
            f.write("None\n")

        f.write("\n" + reflection_text + "\n")


# -------------------------
# Main (same structure, but now calls functions)
# -------------------------
def main():
    try:
        with open("CalPoly_BingeDrinking.txt", 'r') as file:
            for line in file:
                if not line.startswith('#') and line.strip():
                    if line.startswith('Recent'):
                        line1 = line.split(',')
                        category = line1[0]
                        year = line1[1]
                        term = line1[2]
                        metric = line1[3]
                        group = line1[4]
                        time = line1[5]
                        percent = float(line1[6])
                        time_of_recent_drink.append(
                            Binge_Class.DrinkingInfo(category, year, term, metric, group, time, percent)
                        )

                    if line.startswith('Student'):
                        line1 = line.split(',')
                        category = line1[0]
                        year = line1[1]
                        term = line1[2]
                        metric = line1[3]
                        group = line1[4]
                        time = line1[5]
                        percent = float(line1[6])
                        all_students.append(
                            Binge_Class.DrinkingInfo(category, year, term, metric, group, time, percent)
                        )

                    if line.startswith('Drinkers'):
                        line1 = line.split(',')
                        category = line1[0]
                        year = line1[1]
                        term = line1[2]
                        metric = line1[3]
                        group = line1[4]
                        time = line1[5]
                        percent = float(line1[6])
                        drinker_students.append(
                            Binge_Class.DrinkingInfo(category, year, term, metric, group, time, percent)
                        )

        # Anahi
        # NEW: call analysis now
        print("\n=== PROGRAM OUTPUT ===\n")
        # summary()  # optional (can be a lot of output)

        highest_info = highest_incident_rate_recent()
        top_recent = most_likely()
        avg_info = average_percentage()
        dict_info = dictionary_summary()
        reflection_text = social_responsibility_message(top_recent)

        # Optional: write results to a report file
        write_report(
            "calpoly_report.txt",
            highest_info,
            avg_info,
            dict_info,
            top_recent,
            reflection_text
        )
        print("Saved report to calpoly_report.txt")

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    main()