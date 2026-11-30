import csv
from datetime import datetime

input_file = "archive/netflix_titles.csv"
output_file = "cleaned_netflix.csv"

seen_rows = set()
cleaned_rows = []
duplicates_count = 0
missing_dropped = 0

with open(input_file, mode="r", encoding="utf-8") as f:
	reader = csv.DictReader(f)
	fieldnames = reader.fieldnames

	for row in reader:
		# 1. Remove duplicate records
		row_tuple = tuple(row.items())
		if row_tuple in seen_rows:
			duplicates_count += 1
			continue
		seen_rows.add(row_tuple)

		# 2. Clean inconsistent whitespace
		for col in fieldnames:
			if row[col] is not None:
				row[col] = row[col].strip()

		# 3. Drop rows missing essential fields (date_added or duration)
		if not row["date_added"] or not row["duration"]:
			missing_dropped += 1
			continue

		# 4. Handle missing text values
		if not row["director"]:
			row["director"] = "Unknown"
		if not row["cast"]:
			row["cast"] = "Unknown"
		if not row["country"]:
			row["country"] = "Unknown"
		if not row["rating"]:
			row["rating"] = "Not Rated"

		# 5. Standardize data types (date_added -> YYYY-MM-DD, release_year -> int)
		try:
			parsed_date = datetime.strptime(row["date_added"], "%B %d, %Y")
			row["date_added"] = parsed_date.strftime("%Y-%m-%d")
		except ValueError:
			pass

		row["release_year"] = int(row["release_year"])
		cleaned_rows.append(row)

with open(output_file, mode="w", encoding="utf-8", newline="") as f:
	writer = csv.DictWriter(f, fieldnames=fieldnames)
	writer.writeheader()
	writer.writerows(cleaned_rows)

print("Cleaning complete!")
print("Duplicates removed:", duplicates_count)
print("Rows dropped due to missing date/duration:", missing_dropped)
print("Final cleaned row count:", len(cleaned_rows))
